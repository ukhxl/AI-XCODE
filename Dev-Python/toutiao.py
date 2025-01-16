from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from bs4 import BeautifulSoup
import time

def fetch_article_with_selenium():
    try:
        # 用户输入 URL
        url = input("请输入今日头条文章的 URL: ").strip()
        if not url.startswith("http"):
            print("请输入有效的 URL（以 http 或 https 开头）")
            return

        # 配置 Selenium
        driver_path = r"C:\Users\SuperAdministrator\Desktop\chromedriver-win64\chromedriver-win64/chromedriver.exe"  # 替换为实际 ChromeDriver 路径
        service = Service(driver_path)
        options = webdriver.ChromeOptions()
        options.add_argument("--headless")  # 无界面模式
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-webrtc")  # 禁用 WebRTC
        options.add_argument("--disable-ipv6")  # 可选，禁用 IPv6
        driver = webdriver.Chrome(service=service, options=options)

        # 加载页面
        driver.get(url)
        time.sleep(3)  # 等待页面加载完成

        # 使用 BeautifulSoup 解析动态内容
        soup = BeautifulSoup(driver.page_source, "html.parser")
        driver.quit()

        # 提取标题
        title_element = soup.find("h1")  # 根据实际 HTML 结构调整
        title = title_element.get_text() if title_element else "标题未找到"

        # 提取正文
        content_elements = soup.find_all("p")
        content = "\n".join(p.get_text() for p in content_elements) if content_elements else "正文未找到"

        # 格式化为 Markdown
        markdown_content = f"# {title}\n\n{content}"

        # 保存到文件
        filename = f"{title}.md".replace("/", "_").replace("\\", "_")
        with open(filename, "w", encoding="utf-8") as file:
            file.write(markdown_content)

        print(f"文章已保存为 Markdown 文件：{filename}")

    except Exception as e:
        print(f"抓取文章失败: {e}")

# 调用函数
fetch_article_with_selenium()
