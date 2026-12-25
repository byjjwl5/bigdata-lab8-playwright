# -*- coding: utf-8 -*-
"""任务三：页面交互操作练习
打开本地表单页 form_demo.html，用 Playwright 依次完成：
输入文本 → 下拉选择 → 勾选复选框 → 悬停按钮 → 点击提交，并读取提交结果。
"""
import os
import pw_util
from playwright.sync_api import sync_playwright

BASE = os.path.dirname(os.path.abspath(__file__))
FORM_URL = "file:///" + os.path.join(BASE, "form_demo.html").replace("\\", "/")

with sync_playwright() as p:
    browser = pw_util.launch(p, headless=True)
    page = browser.new_page(viewport={"width": 1100, "height": 760})
    page.goto(FORM_URL, wait_until="domcontentloaded")

    print("=" * 66)
    print("任务三：页面交互操作练习（本地表单页 form_demo.html）")
    print("=" * 66)

    # 1. 输入文本
    page.locator("#username").fill("zhangsan")
    print("① 输入框的值：", page.locator("#username").input_value())

    # 2. 下拉选择（label 写法：页面显示“上海”，实际 value 是 shanghai）
    page.locator("#city").select_option(label="上海")
    print("② 下拉选中值(input_value)：", page.locator("#city").input_value(),
          " 可见文本：", page.locator("#city").evaluate("el => el.options[el.selectedIndex].text"))

    # 3. 复选框勾选
    page.locator("#agreement").check()
    print("③ 复选框状态 is_checked()：", page.locator("#agreement").is_checked())

    # 4. 悬停 + 点击提交
    page.locator("#submit").hover()
    print("④ 鼠标已悬停到提交按钮，按钮背景色：",
          page.locator("#submit").evaluate("el => getComputedStyle(el).backgroundColor"))
    page.locator("#submit").click()
    page.wait_for_function("() => document.querySelector('#result').innerText.trim().length > 0", timeout=5000)
    print("⑤ 提交结果：", page.locator("#result").inner_text())
    print("-" * 66)
    print("结论：fill/select_option/check/hover/click 全部生效；select_option 的")
    print("      label='上海' 对应 value='shanghai'，页面显示文字与提交值并不相同。")
    browser.close()
