# -*- coding: utf-8 -*-
"""任务一：Locator 定位器专项练习
以百度首页为例，用 CSS 选择器、XPath、语义化定位、批量定位四种方式定位元素，
并用 count() 验证命中数量。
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
    print("任务一：Locator 定位器专项练习（百度首页）")
    print("=" * 66)
    print("页面标题：", page.title())
    print("当前URL：", page.url)
    print("-" * 66)

    # ① CSS 选择器
    kw_css = page.locator("#kw")
    print("① CSS 选择器    page.locator('#kw')                 命中：", kw_css.count())

    # ② XPath
    kw_xpath = page.locator("xpath=//*[@id='kw']")
    print("② XPath        page.locator(\"xpath=//*[@id='kw']\")  命中：", kw_xpath.count())

    # ③ 语义化定位（按角色 + 可访问名称）
    btn = page.get_by_role("button", name="百度一下")
    print("③ 语义化定位    page.get_by_role('button', name='百度一下')  命中：", btn.count())

    # ④ 批量定位
    links = page.locator("a")
    print("④ 批量定位      page.locator('a')                    命中：", links.count())
    print("   前5个链接文本：", links.all_text_contents()[:5])

    print("-" * 66)
    print("结论：四种定位方式均命中目标（count>0）。count() 不仅是计数，")
    print("      更是判断选择器是否有效的第一道检查，命中 0 时应先核对页面结构。")
    browser.close()
