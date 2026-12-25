# -*- coding: utf-8 -*-
"""给 form_demo.html 拍一张交互后的页面图，用于任务三截图。"""
import os
import pw_util
from playwright.sync_api import sync_playwright

BASE = os.path.dirname(os.path.abspath(__file__))
URL = "file:///" + os.path.join(BASE, "form_demo.html").replace("\\", "/")
OUT = os.path.join(BASE, "screenshots", "form_demo.png")

with sync_playwright() as p:
    b = pw_util.launch(p, headless=True)
    pg = b.new_page(viewport={"width": 720, "height": 430})
    pg.goto(URL, wait_until="domcontentloaded")
    pg.locator("#username").fill("zhangsan")
    pg.locator("#city").select_option(label="上海")
    pg.locator("#agreement").check()
    pg.locator("#submit").hover()
    pg.locator("#submit").click()
    pg.wait_for_function("() => document.querySelector('#result').innerText.trim().length > 0")
    pg.screenshot(path=OUT)
    b.close()
print("form_demo.png 已生成")
