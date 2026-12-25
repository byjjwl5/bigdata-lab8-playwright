# -*- coding: utf-8 -*-
"""任务二：内容提取专项练习
以百度首页为例，练习 文本提取(inner_text)、属性提取(get_attribute)、
批量提取(all_text_contents / evaluate_all) 三类内容提取方法。
"""
import pw_util
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = pw_util.launch(p, headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    pw_util.goto(page, "https://www.baidu.com")
    page.wait_for_selector("#kw", state="attached", timeout=20000)
    page.wait_for_timeout(1200)

    print("=" * 66)
    print("任务二：内容提取专项练习（百度首页）")
    print("=" * 66)

    # ① 文本提取
    btn_text = page.get_by_role("button", name="百度一下").inner_text()
    print("① 文本提取 inner_text()       按钮文本：", btn_text)
    nav_first = page.locator("#s-top-left a").first
    print("   inner_text() 首个导航链接：", repr(nav_first.inner_text()))
    print("   text_content() 同一链接：", repr(nav_first.text_content()))

    # ② 属性提取
    placeholder = page.locator("#kw").get_attribute("placeholder")
    print("② 属性提取 get_attribute()    搜索框 placeholder：", placeholder)
    missing = page.locator("#kw").get_attribute("data-not-exist")
    print("   不存在的属性返回：", missing)

    # ③ 批量提取：all_text_contents()
    nav_texts = page.locator("#s-top-left a").all_text_contents()
    print("③ 批量提取 all_text_contents()  导航链接共", len(nav_texts), "个：", nav_texts[:8])

    # ④ 批量提取：evaluate_all() 一次取多个属性
    hrefs = page.locator("a[href]").evaluate_all("els => els.map(e => e.href)")
    print("④ 批量提取 evaluate_all()      带 href 的链接共", len(hrefs), "个")
    print("   前3个 href：", hrefs[:3])

    print("-" * 66)
    print("结论：inner_text() 取渲染后的可见文本；text_content() 取节点内全部文本；")
    print("      get_attribute() 取属性（不存在返回 None）；all_text_contents() 批量取文本；")
    print("      evaluate_all() 在页面内用 JS 批量映射，可同时取多个属性，返回结构可自定义。")
    browser.close()
