# Python生成HTML UI并驱动Selenium

这个项目演示了如何使用Python生成HTML用户界面，并使用Selenium进行自动化测试。

## 功能特性

✅ **动态生成HTML UI** - 使用Python代码生成完整的HTML界面
✅ **美观的UI设计** - 渐变背景、响应式布局、平滑动画
✅ **Selenium自动化** - 自动填充表单、提交数据、截图保存
✅ **中文支持** - 完全支持中文显示和输入
✅ **易于扩展** - 清晰的代码结构，方便定制

## 安装依赖

### 1. 安装Python包

```bash
pip install -r requirements.txt
```

### 2. 安装ChromeDriver

**方法一：使用webdriver-manager（推荐）**

代码已包含webdriver-manager，会自动下载ChromeDriver。

**方法二：手动安装**

1. 访问 https://chromedriver.chromium.org/downloads
2. 下载与你的Chrome浏览器版本匹配的ChromeDriver
3. 将ChromeDriver添加到系统PATH中

## 使用方法

### 基本运行

```bash
python selenium_html_ui.py
```

### 运行流程

脚本会自动执行以下步骤：

1. 📝 生成HTML UI文件（test_ui.html）
2. 🔧 初始化Chrome浏览器
3. 🌐 打开生成的HTML页面
4. 🤖 自动填充表单并提交
5. 📸 保存截图
6. 🔄 清空表单并进行第二次测试
7. 🔚 5秒后关闭浏览器

### 自定义选项

#### 无界面模式（Headless）

```python
driver = SeleniumDriver(headless=True)
```

#### 修改HTML UI

编辑 `HTMLUIGenerator.generate_sample_ui()` 方法中的HTML内容。

#### 自定义测试数据

修改 `main()` 函数中的测试数据：

```python
driver.fill_form(
    username="你的用户名",
    email="your@email.com",
    message="你的消息内容"
)
```

## 项目结构

```
d:/cursor/
├── selenium_html_ui.py    # 主程序文件
├── requirements.txt       # Python依赖
├── README_selenium.md     # 本文档
├── test_ui.html          # 生成的HTML文件（运行后）
├── test_screenshot_1.png # 第一次测试截图（运行后）
└── test_screenshot_2.png # 第二次测试截图（运行后）
```

## 代码说明

### 类结构

#### `HTMLUIGenerator`
- 负责生成HTML用户界面
- `generate_sample_ui()`: 生成HTML内容
- `save_html()`: 保存HTML到文件

#### `SeleniumDriver`
- 负责浏览器自动化操作
- `setup_driver()`: 初始化Chrome驱动
- `open_html()`: 打开HTML文件
- `fill_form()`: 填充表单
- `submit_form()`: 提交表单
- `clear_form()`: 清空表单
- `get_submit_count()`: 获取提交次数
- `take_screenshot()`: 截图
- `close()`: 关闭浏览器

## 示例输出

```
============================================================
🚀 Python生成HTML UI并使用Selenium驱动
============================================================

📝 步骤1: 生成HTML UI...
✅ HTML文件已保存: d:\cursor\test_ui.html

🔧 步骤2: 初始化Selenium驱动...
✅ Chrome驱动初始化成功

🌐 步骤3: 打开HTML页面...
✅ 已打开HTML: file:///d:/cursor/test_ui.html

🤖 步骤4: 执行自动化测试...

--- 测试用例 1 ---
✅ 已填写用户名: 张三
✅ 已填写邮箱: zhangsan@example.com
✅ 已填写消息: 这是第一条测试消息
✅ 已点击提交按钮
✅ 表单提交结果:
✅ 提交成功！
用户名: 张三
邮箱: zhangsan@example.com
消息: 这是第一条测试消息
✅ 当前提交次数: 1
✅ 已保存截图: test_screenshot_1.png

--- 测试用例 2 ---
✅ 已清空表单
✅ 已填写用户名: 李四
✅ 已填写邮箱: lisi@example.com
✅ 已填写消息: 这是第二条测试消息，测试Selenium自动化功能
✅ 已点击提交按钮
✅ 表单提交结果:
✅ 提交成功！
用户名: 李四
邮箱: lisi@example.com
消息: 这是第二条测试消息，测试Selenium自动化功能
✅ 当前提交次数: 2
✅ 已保存截图: test_screenshot_2.png

⏰ 浏览器将在5秒后关闭...

🔚 步骤7: 关闭浏览器...
✅ 浏览器已关闭

============================================================
✅ 测试完成!
============================================================
```

## 常见问题

### Q: ChromeDriver版本不匹配
A: 使用 `pip install webdriver-manager` 自动管理驱动版本

### Q: 找不到元素
A: 增加等待时间或使用显式等待（WebDriverWait）

### Q: 浏览器无法打开
A: 检查Chrome是否正确安装，或尝试使用headless模式

### Q: 中文显示乱码
A: 确保HTML文件使用UTF-8编码保存

## 扩展应用

- 🌐 **Web自动化测试** - 测试网站功能
- 📊 **数据采集** - 爬取网页数据
- 🔄 **自动化流程** - 自动化重复性操作
- 📈 **生成报告** - 动态生成HTML报告
- 🎮 **交互演示** - 创建交互式演示

## 许可证

MIT License

## 作者

Created with Python + Selenium
