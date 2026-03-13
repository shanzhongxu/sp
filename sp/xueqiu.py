from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options  # 导入Options
import time
from bs4 import BeautifulSoup

# 设置 Chrome WebDriver 为无头模式
chrome_options = Options()
chrome_options.add_argument("--headless")  # 启用无头模式
chrome_options.add_argument("--disable-gpu")  # 禁用GPU加速
chrome_options.add_argument("--no-sandbox")  # 防止在某些环境下出现问题

# 设置 Chrome WebDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

# 打开网页
url = 'https://xueqiu.com/S/SZ002178?md5__1038=YqGOBKSG8Dk3DseYYIq7IM0UDnnStSfeD'
driver.get(url)

# 等待页面加载（根据需要调整等待时间）
time.sleep(5)  # 根据页面加载情况调整等待时间

# 获取页面的 HTML 内容
html_content = driver.page_source

# 使用 BeautifulSoup 解析 HTML 内容
soup = BeautifulSoup(html_content, 'html.parser')

# 查找所有具有 stock-widget 类的 div 元素
stock_widgets = soup.find_all('div', class_='stock-widget')

# 提取前两个 stock-widget 中的 widget-content 内容
for i, widget in enumerate(stock_widgets[:2]):  # 只取前两个
    widget_content = widget.find('div', class_='widget-content')
    if widget_content:
        print(f"第{i+1}个 widget-content 内容：")
        print(widget_content.get_text(strip=True))
    else:
        print(f"第{i+1}个 widget-content 内容未找到")

# 关闭浏览器
driver.quit()
