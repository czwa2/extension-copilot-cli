"""
Python script that generates HTML UI and drives Selenium
生成HTML UI并使用Selenium驱动的Python脚本
"""

import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


class HTMLUIGenerator:
    """生成HTML用户界面的类"""
    
    def __init__(self, filename="generated_ui.html"):
        self.filename = filename
        self.html_content = ""
    
    def generate_sample_ui(self):
        """生成示例HTML UI"""
        self.html_content = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Python生成的UI界面</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Microsoft YaHei', Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        
        .container {
            background: white;
            padding: 40px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            max-width: 500px;
            width: 100%;
        }
        
        h1 {
            color: #333;
            text-align: center;
            margin-bottom: 30px;
            font-size: 28px;
        }
        
        .form-group {
            margin-bottom: 20px;
        }
        
        label {
            display: block;
            margin-bottom: 8px;
            color: #555;
            font-weight: bold;
        }
        
        input[type="text"],
        input[type="email"],
        textarea {
            width: 100%;
            padding: 12px;
            border: 2px solid #ddd;
            border-radius: 8px;
            font-size: 14px;
            transition: border-color 0.3s;
        }
        
        input[type="text"]:focus,
        input[type="email"]:focus,
        textarea:focus {
            outline: none;
            border-color: #667eea;
        }
        
        textarea {
            resize: vertical;
            min-height: 100px;
        }
        
        .button-group {
            display: flex;
            gap: 10px;
            margin-top: 30px;
        }
        
        button {
            flex: 1;
            padding: 12px 24px;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s;
        }
        
        .btn-submit {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        
        .btn-submit:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }
        
        .btn-clear {
            background: #f0f0f0;
            color: #666;
        }
        
        .btn-clear:hover {
            background: #e0e0e0;
        }
        
        #result {
            margin-top: 20px;
            padding: 15px;
            border-radius: 8px;
            display: none;
        }
        
        .success {
            background: #d4edda;
            border: 1px solid #c3e6cb;
            color: #155724;
        }
        
        .info {
            background: #d1ecf1;
            border: 1px solid #bee5eb;
            color: #0c5460;
        }
        
        .counter {
            text-align: center;
            margin-top: 20px;
            color: #666;
            font-size: 14px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 Python + Selenium 测试界面</h1>
        
        <form id="testForm">
            <div class="form-group">
                <label for="username">用户名:</label>
                <input type="text" id="username" name="username" placeholder="请输入用户名">
            </div>
            
            <div class="form-group">
                <label for="email">邮箱:</label>
                <input type="email" id="email" name="email" placeholder="请输入邮箱">
            </div>
            
            <div class="form-group">
                <label for="message">消息:</label>
                <textarea id="message" name="message" placeholder="请输入消息内容"></textarea>
            </div>
            
            <div class="button-group">
                <button type="submit" class="btn-submit" id="submitBtn">提交</button>
                <button type="button" class="btn-clear" id="clearBtn">清空</button>
            </div>
        </form>
        
        <div id="result"></div>
        
        <div class="counter">
            <p>提交次数: <span id="submitCount">0</span></p>
        </div>
    </div>
    
    <script>
        let submitCount = 0;
        
        document.getElementById('testForm').addEventListener('submit', function(e) {
            e.preventDefault();
            
            const username = document.getElementById('username').value;
            const email = document.getElementById('email').value;
            const message = document.getElementById('message').value;
            
            const resultDiv = document.getElementById('result');
            
            if (username && email && message) {
                submitCount++;
                document.getElementById('submitCount').textContent = submitCount;
                
                resultDiv.className = 'success';
                resultDiv.innerHTML = `
                    <h3>✅ 提交成功！</h3>
                    <p><strong>用户名:</strong> ${username}</p>
                    <p><strong>邮箱:</strong> ${email}</p>
                    <p><strong>消息:</strong> ${message}</p>
                `;
                resultDiv.style.display = 'block';
            } else {
                resultDiv.className = 'info';
                resultDiv.innerHTML = '<p>⚠️ 请填写所有字段</p>';
                resultDiv.style.display = 'block';
            }
        });
        
        document.getElementById('clearBtn').addEventListener('click', function() {
            document.getElementById('testForm').reset();
            document.getElementById('result').style.display = 'none';
        });
    </script>
</body>
</html>
"""
        return self.html_content
    
    def save_html(self):
        """保存HTML到文件"""
        with open(self.filename, 'w', encoding='utf-8') as f:
            f.write(self.html_content)
        return os.path.abspath(self.filename)


class SeleniumDriver:
    """Selenium驱动类"""
    
    def __init__(self, headless=False):
        self.driver = None
        self.headless = headless
    
    def setup_driver(self):
        """设置Chrome驱动"""
        chrome_options = Options()
        if self.headless:
            chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--window-size=1920,1080')
        
        try:
            self.driver = webdriver.Chrome(options=chrome_options)
            print("✅ Chrome驱动初始化成功")
            return True
        except Exception as e:
            print(f"❌ Chrome驱动初始化失败: {e}")
            print("提示: 请确保已安装ChromeDriver或使用 'pip install webdriver-manager'")
            return False
    
    def open_html(self, html_path):
        """打开HTML文件"""
        if not self.driver:
            print("❌ 驱动未初始化")
            return False
        
        try:
            file_url = f"file:///{html_path.replace(os.sep, '/')}"
            self.driver.get(file_url)
            print(f"✅ 已打开HTML: {file_url}")
            return True
        except Exception as e:
            print(f"❌ 打开HTML失败: {e}")
            return False
    
    def fill_form(self, username, email, message):
        """填充表单"""
        try:
            # 等待页面加载
            wait = WebDriverWait(self.driver, 10)
            
            # 填写用户名
            username_input = wait.until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            username_input.clear()
            username_input.send_keys(username)
            print(f"✅ 已填写用户名: {username}")
            
            # 填写邮箱
            email_input = self.driver.find_element(By.ID, "email")
            email_input.clear()
            email_input.send_keys(email)
            print(f"✅ 已填写邮箱: {email}")
            
            # 填写消息
            message_input = self.driver.find_element(By.ID, "message")
            message_input.clear()
            message_input.send_keys(message)
            print(f"✅ 已填写消息: {message}")
            
            return True
        except Exception as e:
            print(f"❌ 填充表单失败: {e}")
            return False
    
    def submit_form(self):
        """提交表单"""
        try:
            submit_button = self.driver.find_element(By.ID, "submitBtn")
            submit_button.click()
            print("✅ 已点击提交按钮")
            
            # 等待结果显示
            time.sleep(1)
            
            # 获取结果
            result_div = self.driver.find_element(By.ID, "result")
            if result_div.is_displayed():
                result_text = result_div.text
                print(f"✅ 表单提交结果:\n{result_text}")
                return True
        except Exception as e:
            print(f"❌ 提交表单失败: {e}")
            return False
    
    def clear_form(self):
        """清空表单"""
        try:
            clear_button = self.driver.find_element(By.ID, "clearBtn")
            clear_button.click()
            print("✅ 已清空表单")
            time.sleep(0.5)
            return True
        except Exception as e:
            print(f"❌ 清空表单失败: {e}")
            return False
    
    def get_submit_count(self):
        """获取提交次数"""
        try:
            count_element = self.driver.find_element(By.ID, "submitCount")
            count = count_element.text
            print(f"✅ 当前提交次数: {count}")
            return count
        except Exception as e:
            print(f"❌ 获取提交次数失败: {e}")
            return None
    
    def take_screenshot(self, filename="screenshot.png"):
        """截图"""
        try:
            self.driver.save_screenshot(filename)
            print(f"✅ 已保存截图: {filename}")
            return True
        except Exception as e:
            print(f"❌ 截图失败: {e}")
            return False
    
    def close(self):
        """关闭浏览器"""
        if self.driver:
            self.driver.quit()
            print("✅ 浏览器已关闭")


def main():
    """主函数"""
    print("=" * 60)
    print("🚀 Python生成HTML UI并使用Selenium驱动")
    print("=" * 60)
    
    # 步骤1: 生成HTML UI
    print("\n📝 步骤1: 生成HTML UI...")
    generator = HTMLUIGenerator("test_ui.html")
    generator.generate_sample_ui()
    html_path = generator.save_html()
    print(f"✅ HTML文件已保存: {html_path}")
    
    # 步骤2: 初始化Selenium驱动
    print("\n🔧 步骤2: 初始化Selenium驱动...")
    driver = SeleniumDriver(headless=False)  # 设置为True可无界面运行
    
    if not driver.setup_driver():
        print("\n❌ 驱动初始化失败，程序退出")
        return
    
    try:
        # 步骤3: 打开HTML页面
        print("\n🌐 步骤3: 打开HTML页面...")
        if not driver.open_html(html_path):
            return
        
        time.sleep(2)  # 等待页面完全加载
        
        # 步骤4: 自动化测试 - 第一次提交
        print("\n🤖 步骤4: 执行自动化测试...")
        print("\n--- 测试用例 1 ---")
        driver.fill_form(
            username="张三",
            email="zhangsan@example.com",
            message="这是第一条测试消息"
        )
        driver.submit_form()
        driver.get_submit_count()
        time.sleep(2)
        
        # 截图
        driver.take_screenshot("test_screenshot_1.png")
        
        # 步骤5: 清空并再次测试
        print("\n--- 测试用例 2 ---")
        driver.clear_form()
        time.sleep(1)
        
        driver.fill_form(
            username="李四",
            email="lisi@example.com",
            message="这是第二条测试消息，测试Selenium自动化功能"
        )
        driver.submit_form()
        driver.get_submit_count()
        time.sleep(2)
        
        # 再次截图
        driver.take_screenshot("test_screenshot_2.png")
        
        # 步骤6: 保持浏览器打开一段时间以便查看
        print("\n⏰ 浏览器将在5秒后关闭...")
        time.sleep(5)
        
    except Exception as e:
        print(f"\n❌ 执行过程中出错: {e}")
    
    finally:
        # 步骤7: 关闭浏览器
        print("\n🔚 步骤7: 关闭浏览器...")
        driver.close()
    
    print("\n" + "=" * 60)
    print("✅ 测试完成!")
    print("=" * 60)


if __name__ == "__main__":
    main()
