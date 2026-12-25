# -*- coding: utf-8 -*-
"""把各任务的真实代码与真实运行输出渲染为报告截图（HTML -> Chromium 整页截图）。"""
import os
import html
import pw_util
from playwright.sync_api import sync_playwright

BASE = os.path.dirname(os.path.abspath(__file__))
SHOT = os.path.join(BASE, "screenshots")
os.makedirs(SHOT, exist_ok=True)


def read(p):
    return open(p, encoding="utf-8").read().rstrip()


PAGE_TPL = """<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:"Microsoft YaHei","Consolas",monospace;background:#eef1f6;padding:18px;width:1040px}}
.card{{background:#fff;border:1px solid #d5dbe5;border-radius:10px;overflow:hidden;box-shadow:0 2px 8px rgba(0,0,0,.06)}}
.head{{background:linear-gradient(90deg,#1a5fb4,#3584e4);color:#fff;padding:11px 16px;font-size:16px;font-weight:bold}}
.head small{{font-weight:normal;font-size:12.5px;opacity:.92;margin-left:10px}}
.sub{{background:#eaf2fc;color:#264a7a;padding:6px 16px;font-size:12.5px;border-top:1px solid #d5dbe5;border-bottom:1px solid #d5dbe5}}
.code{{background:#fbfbfd;padding:12px 16px;font-family:Consolas,"Microsoft YaHei",monospace;font-size:12.4px;line-height:1.55;white-space:pre-wrap;color:#1f2328}}
.term{{background:#1e1e1e;color:#d6e2d6;padding:14px 16px;font-family:Consolas,"Microsoft YaHei",monospace;font-size:12.8px;line-height:1.65;white-space:pre-wrap}}
.imgbox{{padding:12px 16px;background:#f7f8fa}}
.imgbox img{{border:1px solid #cfd6e0;border-radius:6px;display:block;margin-bottom:8px;max-width:100%}}
.cap{{font-size:12px;color:#5f6b7a;margin-bottom:6px}}
table.mini{{border-collapse:collapse;width:100%;font-size:12.4px;margin:4px 0 2px}}
table.mini th,table.mini td{{border:1px solid #d5dbe5;padding:5px 8px;text-align:left}}
table.mini th{{background:#eaf2fc;color:#1a4b8c}}
.wrap{{padding:12px 16px}}
</style></head><body>
<div class="card"><div class="head">{title}<small>{subtitle}</small></div>{body}</div>
</body></html>"""


def card(title, subtitle, parts):
    return PAGE_TPL.format(title=title, subtitle=subtitle, body="".join(parts))


def code_block(label, code):
    return f'<div class="sub">{label}</div><div class="code">{html.escape(code)}</div>'


def term_block(label, text):
    return f'<div class="sub">{label}</div><div class="term">{html.escape(text)}</div>'


def img_block(label, img_rel, width):
    return (f'<div class="sub">{label}</div><div class="imgbox">'
            f'<img src="{img_rel}" style="width:{width}px"></div>')


# 任务1
t1 = read(os.path.join(BASE, "task1_locators.py"))
o1 = read(os.path.join(BASE, "data", "task1_output.txt"))
html1 = card("任务一：Locator 定位器专项练习", "百度首页 · 四种定位方式 + count() 验证",
             [code_block("task1_locators.py", t1), term_block("运行结果", o1)])
open(os.path.join(SHOT, "s1.html"), "w", encoding="utf-8").write(html1)

# 任务2
t2 = read(os.path.join(BASE, "task2_extract.py"))
o2 = read(os.path.join(BASE, "data", "task2_output.txt"))
html2 = card("任务二：内容提取专项练习", "百度首页 · inner_text / get_attribute / all_text_contents / evaluate_all",
             [code_block("task2_extract.py", t2), term_block("运行结果", o2)])
open(os.path.join(SHOT, "s2.html"), "w", encoding="utf-8").write(html2)

# 任务3
t3 = read(os.path.join(BASE, "task3_interaction.py"))
o3 = read(os.path.join(BASE, "data", "task3_output.txt"))
html3 = card("任务三：页面交互操作练习", "本地表单页 form_demo.html · 输入/下拉/勾选/悬停/提交",
             [img_block("form_demo.html 交互后页面（用户名 zhangsan、城市上海、已勾选协议、已提交）", "form_demo.png", 520),
              code_block("task3_interaction.py", t3), term_block("运行结果", o3)])
open(os.path.join(SHOT, "s3.html"), "w", encoding="utf-8").write(html3)

# 任务4
t4 = read(os.path.join(BASE, "task4_dynamic.py"))
o4 = read(os.path.join(BASE, "data", "task4_output.txt"))
csv_prev = read(os.path.join(BASE, "data", "movies.csv")).splitlines()[:8]
rows = [r.split(",") for r in csv_prev[1:]]
tbl = ('<div class="sub">data/movies.csv 文件内容（前 7 条，共 100 条，UTF-8-SIG 编码）</div>'
       '<div class="wrap"><table class="mini"><tr>' +
       "".join(f"<th>{html.escape(c)}</th>" for c in ["书名", "类型", "地区", "上映时间", "时长", "评分"]) +
       "</tr>")
for r in rows:
    tbl += "<tr>" + "".join(f"<td>{html.escape(x)}</td>" for x in r) + "</tr>"
tbl += "</table></div>"
html4 = card("任务四：动态JS渲染页面爬取与 CSV 保存", "百度图片滚动加载 + 电影列表站增量翻页（el-card / el-pagination）",
             [code_block("task4_dynamic.py", t4), term_block("运行结果", o4), tbl])
open(os.path.join(SHOT, "s4.html"), "w", encoding="utf-8").write(html4)

# 渲染为 PNG
targets = [("s1.html", "task1.png"), ("s2.html", "task2.png"),
           ("s3.html", "task3.png"), ("s4.html", "task4.png")]
with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    for hname, pname in targets:
        pg = b.new_page(viewport={"width": 1080, "height": 900})
        pg.goto("file:///" + os.path.join(SHOT, hname).replace("\\", "/"))
        pg.wait_for_timeout(400)
        out = os.path.join(SHOT, pname)
        pg.screenshot(path=out, full_page=True)
        print("生成", pname, os.path.getsize(out), "字节")
        pg.close()
    b.close()
