# 实验8 Playwright 实践（二）—— 元素定位、内容提取、页面交互与动态页面爬取

大数据采集与处理 · 实验8（参考书实践10）—— Locator 定位器、内容提取 API、表单交互操作，以及基于滚动懒加载 / 分页器的动态页面采集。

## 实验内容与结果

| 任务 | 内容 | 关键 API | 运行结果 |
|---|---|---|---|
| 任务1 | Locator 定位器专项练习（百度首页） | `locator('#kw')`、`locator("xpath=...")`、`get_by_role()`、`count()` | CSS 命中 1、XPath 命中 1、role=button「百度一下」命中 1、`a` 批量 71 个 |
| 任务2 | 内容提取专项练习（百度首页） | `inner_text()`、`text_content()`、`get_attribute()`、`all_text_contents()`、`evaluate_all()` | 按钮文本「百度一下」、导航链接 21 个、带 href 链接 69 个、不存在属性返回 None |
| 任务3 | 页面交互操作（本地 `form_demo.html`） | `fill()`、`select_option(label=)`、`check()`、`hover()`、`click()` | 提交结果「提交成功：用户名=zhangsan，城市=上海，已同意协议=true」 |
| 任务4(上) | 百度图片「风景」懒加载滚动 | `mouse.wheel()`、`evaluate()` 统计 | 滚动前 43 张大图 → 滚动 3 次后 170 张，增量 127 |
| 任务4(下) | 电影列表站 ssr1.scrape.center 分页采集 | `wait_for_function()`、`.el-card`、`.btn-next` 禁用判断 | 翻 10 页共 100 条，落成 `data/movies.csv`（书名/类型/地区/上映时间/时长/评分） |

## 运行方式

```bash
# 1. 安装依赖与 Chromium 内核（国内可指定镜像源）
python -m pip install -r requirements.txt
set PLAYWRIGHT_BROWSERS_PATH=D:/ms-playwright
set PLAYWRIGHT_DOWNLOAD_HOST=https://npmmirror.com/mirrors/playwright/
python -m playwright install chromium

# 2. 依次运行 4 个任务脚本（项目根目录）
python task1_locators.py
python task2_extract.py
python task3_interaction.py
python task4_dynamic.py
```

说明：脚本通过 `pw_util.py` 统一设置内核目录，并在环境存在 `HTTPS_PROXY` 时让浏览器走同一代理、`goto` 带重试，保证网络抖动时仍可稳定运行。任务3 使用本地 `form_demo.html`，不依赖外网。各脚本运行输出已保存到 `data/task*_output.txt`。

## 文件说明

- `task1_locators.py`：CSS / XPath / 语义化 / 批量四种定位
- `task2_extract.py`：文本、属性、批量提取与 JS 批量映射
- `task3_interaction.py`：输入、下拉、复选、悬停、点击提交
- `task4_dynamic.py`：百度图片懒加载滚动 + 电影站 Element UI 分页翻页采集
- `form_demo.html`：本地表单演示页（任务3 使用）
- `pw_util.py`：公共辅助（内核目录、代理、带重试的 goto）
- `shot_form.py`：单独渲染本地表单页截图 `screenshots/form_demo.png`
- `gen_screenshots.py`：把真实代码与运行输出渲染为报告截图
- `data/`：各任务运行输出、电影列表 `movies.csv`
- `screenshots/`：4 张报告截图与表单页截图
- `大数据采集与处理实验报告-8-已完成.docx`：填写完成的实验报告
- `作业提交说明.txt`：提交说明

## 环境

Python 3.13.14 + playwright 1.66.1 + Chromium 161.0.8219.4，Windows 11。
