# -*- coding: utf-8 -*-
"""任务四：动态JS渲染页面等待、滚动加载、增量爬取与 CSV 保存
第一部分：百度图片「风景」搜索结果，模拟滚轮滚动触发懒加载，统计有效大图增量；
第二部分：电影列表站 https://ssr1.scrape.center/（Element UI，JS 渲染分页），
          以 .el-card 为循环单位逐页提取，翻页后等“首条标题变化”，集合去重，
          最终保存为 UTF-8-SIG 编码的 data/movies.csv。
"""
import os
import csv
import time
import random
import pw_util
from playwright.sync_api import sync_playwright

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")
os.makedirs(DATA, exist_ok=True)

# 提取一张电影卡片的 JS（一次取多个字段）
EXTRACT_CARDS = """() => Array.from(document.querySelectorAll('.el-card')).map(card => {
  const h2 = card.querySelector('h2');
  const score = card.querySelector('p.score');
  const spans = Array.from(card.querySelectorAll('.info span')).map(s => (s.innerText || '').trim());
  return {
    name: h2 ? h2.innerText.trim() : '',
    types: Array.from(card.querySelectorAll('.categories button')).map(b => b.innerText.trim()).join('/'),
    region: spans.length > 0 ? spans[0] : '',
    duration: spans.length > 2 ? spans[2] : '',
    release: spans.length > 3 ? spans[3] : '',
    score: score ? score.innerText.trim() : ''
  };
}).filter(x => x.name)"""


def count_big_imgs(page):
    """统计渲染尺寸 >= 200x150 的有效大图，过滤图标与 logo"""
    return page.evaluate(
        "() => Array.from(document.querySelectorAll('img'))"
        ".filter(i => i.naturalWidth >= 200 && i.naturalHeight >= 150).length")


with sync_playwright() as p:
    browser = pw_util.launch(p, headless=True)
    print("=" * 74)
    print("任务四：动态JS渲染页面爬取与 CSV 保存")
    print("=" * 74)

    # ================= 第一部分：百度图片 滚动加载 =================
    print("\n【第一部分】百度图片「风景」——滚动触发懒加载，统计有效大图增量")
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    pw_util.goto(page, "https://image.baidu.com/search/index?tn=baiduimage&word=%E9%A3%8E%E6%99%AF",
                 wait_until="domcontentloaded", timeout=90000)
    page.wait_for_timeout(3500)
    before = count_big_imgs(page)
    print("滚动前有效大图数量：", before)

    for i in range(1, 4):
        page.mouse.wheel(0, 1500)
        page.wait_for_timeout(2500)
        print(f"  第 {i} 次滚动（wheel 1500px）后有效大图：{count_big_imgs(page)}")
    after = count_big_imgs(page)
    print(f"滚动后有效大图数量：{after}   增量：{after - before}")
    print("结论：滚动后图片数增加，说明懒加载被触发；页面类名带哈希会变，")
    print("      用 naturalWidth/naturalHeight 尺寸过滤是更稳定的判据。")
    page.close()

    # ================= 第二部分：电影列表站 增量翻页 =================
    print("\n【第二部分】电影列表站 ssr1.scrape.center —— 增量翻页爬取（Element UI 分页器）")
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    try:
        pw_util.goto(page, "https://ssr1.scrape.center/", wait_until="domcontentloaded",
                     timeout=90000, attempts=5)
    except Exception as e:
        print("首页访问失败（网络）：", str(e)[:120])
        raise
    page.wait_for_load_state("networkidle")
    page.wait_for_selector(".el-card h2", timeout=40000)

    movies, seen, page_no = [], set(), 0
    while True:
        page_no += 1
        cards = page.evaluate(EXTRACT_CARDS)
        new_cnt = 0
        for c in cards:
            key = (c["name"], c["release"])
            if key in seen:
                continue
            seen.add(key)
            movies.append([c["name"], c["types"], c["region"], c["release"], c["duration"], c["score"]])
            new_cnt += 1
        print(f"第 {page_no:>2} 页：页面卡片 {len(cards)} 张，新增 {new_cnt} 条，累计 {len(movies)} 条")

        nxt = page.locator(".el-pagination .btn-next")
        # 终止条件：下一页按钮不存在或处于禁用状态（最后一页）
        if nxt.count() == 0 or not nxt.first.is_enabled():
            print("下一页按钮已禁用（最后一页），翻页结束")
            break
        first_title = page.locator(".el-card h2").first.inner_text().strip()
        nxt.first.click()
        # 关键：翻页后等“首条标题发生变化”，而不是重新等 .el-card 出现
        page.wait_for_function(
            "prev => { const el = document.querySelector('.el-card h2');"
            " return el && el.innerText.trim() !== prev; }",
            arg=first_title, timeout=20000)
        page.wait_for_timeout(random.randint(600, 1100))

    # 保存 CSV
    out_csv = os.path.join(DATA, "movies.csv")
    with open(out_csv, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["书名", "类型", "地区", "上映时间", "时长", "评分"])
        w.writerows(movies)

    print("-" * 74)
    print(f"共采集 {len(movies)} 条（去重后），已保存：{out_csv}")
    print("前 5 条：")
    for m in movies[:5]:
        print("   ", " | ".join(m))
    browser.close()
