"""
Python HTTP 请求示例
演示使用 requests 库发送 HTTP 请求的各种方法
"""

import requests
import json
import time
from urllib.parse import urljoin, urlencode

# 1. 基本 HTTP 请求
print("=== 基本 HTTP 请求 ===")

# GET 请求演示
print("向 JSONPlaceholder 发送 GET 请求...")
try:
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    print(f"状态码: {response.status_code}")
    print(f"响应头: {dict(response.headers)}")
    print(f"响应内容: {response.json()}")
except requests.exceptions.RequestException as e:
    print(f"请求失败: {e}")

# POST 请求演示
print("\n发送 POST 请求...")
data = {
    "title": "foo",
    "body": "bar",
    "userId": 1
}
try:
    response = requests.post(
        "https://jsonplaceholder.typicode.com/posts",
        json=data
    )
    print(f"状态码: {response.status_code}")
    print(f"创建的文章ID: {response.json()['id']}")
except requests.exceptions.RequestException as e:
    print(f"请求失败: {e}")

# 2. 请求参数和头信息
print("\n=== 请求参数和头信息 ===")

# 带查询参数的 GET 请求
params = {
    "userId": 1,
    "title_contains": "sunt"
}
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts",
        params=params
    )
    print(f"找到 {len(response.json())} 篇用户1的文章")
except requests.exceptions.RequestException as e:
    print(f"请求失败: {e}")

# 自定义请求头
headers = {
    "User-Agent": "Python 学习脚本",
    "Accept": "application/json",
    "Custom-Header": "自定义值"
}
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        headers=headers
    )
    print(f"使用自定义头的请求成功: {response.status_code}")
except requests.exceptions.RequestException as e:
    print(f"请求失败: {e}")

# 3. 身份验证
print("\n=== 身份验证 ===")

# 基本认证（Basic Authentication）
from requests.auth import HTTPBasicAuth

try:
    response = requests.get(
        "https://httpbin.org/basic-auth/user/passwd",
        auth=HTTPBasicAuth("user", "passwd")
    )
    print(f"基本认证成功: {response.json()}")
except requests.exceptions.RequestException as e:
    print(f"请求失败: {e}")

# Bearer Token 认证
token = "your-token-here"
try:
    response = requests.get(
        "https://api.github.com/user",
        headers={"Authorization": f"Bearer {token}"}
    )
    print(f"Bearer token 响应: {response.status_code}")
except requests.exceptions.RequestException as e:
    print(f"请求失败: {e}")

# 4. 文件上传
print("\n=== 文件上传（FILE UPLOADS） ===")

# 创建测试文件
with open("test_upload.txt", "w") as f:
    f.write("This is a test file for upload.")

# 上传文件
print("上传文件到 httpbin.org...")
try:
    with open("test_upload.txt", "rb") as f:
        # 使用 files 参数上传文件
        files = {"file": f}
        # 发送 POST 请求上传文件
        response = requests.post(
            "https://httpbin.org/post",  # 测试上传的端点
            files=files
        )
        print(f"文件上传成功，状态码: {response.status_code}")
        # 打印服务器接收到的文件信息
        print(f"服务器接收的文件信息: {response.json()['files']}")
        print(f"上传的文件内容: {response.json()['data']}")
except requests.exceptions.RequestException as e:
    print(f"文件上传失败: {e}")
except KeyError:
    print("服务器响应中没有预期的文件信息字段")

# 5. JSON数据处理
print("\n=== JSON数据处理（HANDLING JSON DATA） ===")

# JSON响应处理
print("从API获取JSON数据并处理...")
try:
    # 发送GET请求获取文章列表
    response = requests.get("https://jsonplaceholder.typicode.com/posts")
    # 将JSON响应解析为Python对象
    posts = response.json()

    # 处理JSON数据
    print(f"获取到的文章总数: {len(posts)}")
    print("前5篇文章的标题:")
    for post in posts[:5]:  # 处理前5篇文章
        print(f"  文章 {post['id']}: {post['title']}")

    # 序列化为JSON字符串
    print("\n将前2篇文章序列化为JSON格式:")
    json_string = json.dumps(posts[:2], indent=2, ensure_ascii=False)  # ensure_ascii=False 支持中文显示
    print(json_string)

    # 处理JSON数据的实践示例
    print("\nJSON数据处理实践:")
    # 提取所有文章ID
    post_ids = [post['id'] for post in posts]
    print(f"文章ID列表: {post_ids[:10]}...")  # 只显示前10个

    # 按用户分组文章
    user_posts = {}
    for post in posts:
        user_id = post['userId']
        if user_id not in user_posts:
            user_posts[user_id] = []
        user_posts[user_id].append(post['title'])

    print(f"用户文章分组 (前3个用户):")
    for user_id, titles in list(user_posts.items())[:3]:
        print(f"  用户 {user_id}: {len(titles)} 篇文章")

except requests.exceptions.RequestException as e:
    print(f"请求失败: {e}")
except json.JSONDecodeError as e:
    print(f"JSON解析错误: {e}")

# 6. 会话管理
print("\n=== 会话管理（SESSION MANAGEMENT） ===")

# 创建会话对象
print("创建会话并管理状态...")
# 会话对象可以保持连接、cookie和headers状态
session = requests.Session()

# 设置会话的默认headers
session.headers.update({"User-Agent": "Python Session Example"})

# 使用会话发送请求
print("使用会话发送多个请求...")
try:
    # 第一次请求
    response1 = session.get("https://httpbin.org/get")
    print(f"第一次请求的User-Agent: {response1.json()['headers']['User-Agent']}")

    # 第二次请求（使用同一个会话，保持状态）
    response2 = session.get("https://httpbin.org/get")
    print(f"第二次请求的User-Agent: {response2.json()['headers']['User-Agent']}")

    # 会话会保持cookie和headers，展示会话持久化
    print("\n会话持久化的好处:")
    print("- 保持连接池，减少连接开销")
    print("- 自动管理cookie，保持登录状态")
    print("- 保持一致的headers，避免重复设置")

    # 测试cookie保持
    print("\n测试cookie保持:")
    response3 = session.get("https://httpbin.org/cookies")
    print(f"服务器收到的cookie: {response3.json()}")

except requests.exceptions.RequestException as e:
    print(f"请求失败: {e}")

# 会话的更多使用场景
print("\n会话的高级用法:")
# 设置cookies
session.cookies.set("session_id", "12345")
print("设置了session_id cookie")

# 设置超时
session.timeout = 10
print("设置了会话默认超时时间为10秒")

# 清理会话
print("\n清理会话...")
# session.close()  # 关闭会话释放资源
print("会话已准备完成，可用于需要保持状态的网络操作")

# 7. 超时和重试机制
print("\n=== 超时和重试机制（TIMEOUT AND RETRY） ===")

# 设置超时
print("设置请求超时...")
try:
    # 设置3秒超时，防止请求挂起
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        timeout=3
    )
    print(f"设置超时的请求成功，状态码: {response.status_code}")
    print(f"响应时间: {response.elapsed.total_seconds():.2f}秒")
except requests.exceptions.Timeout:
    print("请求超时，服务器在3秒内没有响应")
except requests.exceptions.RequestException as e:
    print(f"请求失败: {e}")

# 重试机制
print("\n配置重试策略...")
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# 创建会话以应用重试策略
session = requests.Session()
# 配置重试策略
retry_strategy = Retry(
    total=3,              # 最多重试3次
    backoff_factor=1,    # 重试间隔为1, 2, 4秒
    status_forcelist=[408, 429, 500, 502, 503, 504],  # 这些状态码会触发重试
    allowed_methods=["HEAD", "GET", "PUT", "DELETE", "OPTIONS", "TRACE"]
)

# 为HTTP和HTTPS连接配置适配器
adapter = HTTPAdapter(max_retries=retry_strategy)
session.mount("http://", adapter)
session.mount("https://", adapter)

print("使用重试机制发送请求...")
try:
    # 发送可能失败但会重试的请求
    response = session.get(
        "https://httpbin.org/get",
        timeout=2  # 设置较短超时来测试重试
    )
    print(f"重试机制请求成功，状态码: {response.status_code}")
    print(f"最终响应时间: {response.elapsed.total_seconds():.2f}秒")
except requests.exceptions.RequestException as e:
    print(f"重试机制请求最终失败: {e}")

# 超时和重试的实践建议
print("\n超时和重试的最佳实践:")
print("1. 超时设置:")
print("   - 对于普通API请求：5-10秒")
print("   - 对于文件下载：30秒-2分钟")
print("   - 对于用户交互：2-5秒")
print("2. 重试策略:")
print("   - 对于临时性错误（429, 500-503）")
print("   - 使用指数退避避免服务器过载")
print("   - 限制最大重试次数（通常3-5次）")

# 8. 异步并发请求
print("\n=== 异步并发请求（ASYNCHRONOUS REQUESTS） ===")

# 使用多线程实现并发请求
import threading
import queue

def fetch_post(post_id, result_queue):
    """
    获取单篇文章的异步函数
    参数:
        post_id: 文章ID
        result_queue: 结果队列
    """
    try:
        print(f"正在获取文章 {post_id}...")
        # 发送请求获取文章
        response = requests.get(
            f"https://jsonplaceholder.typicode.com/posts/{post_id}",
            timeout=5
        )
        # 将结果放入队列
        result_queue.put((post_id, response.json()))
        print(f"文章 {post_id} 获取成功")
    except requests.exceptions.RequestException as e:
        # 请求失败时放入None
        result_queue.put((post_id, None))
        print(f"文章 {post_id} 获取失败: {e}")

# 并发请求
print("并发获取多篇文章...")
result_queue = queue.Queue()
post_ids = [1, 2, 3, 4, 5]  # 要获取的文章ID列表

# 创建并启动线程
threads = []
for post_id in post_ids:
    # 创建线程
    thread = threading.Thread(target=fetch_post, args=(post_id, result_queue))
    threads.append(thread)
    # 启动线程
    thread.start()

# 等待所有线程完成
print("等待所有线程完成...")
for thread in threads:
    thread.join()

# 处理结果
print("\n处理获取到的文章:")
success_count = 0
while not result_queue.empty():
    post_id, post = result_queue.get()
    if post:
        print(f"文章 {post_id}: {post['title']}")
        success_count += 1
    else:
        print(f"文章 {post_id} 获取失败")

print(f"\n并发请求结果: {success_count}/{len(post_ids)} 成功")

# 性能对比
print("\n并发请求的优势:")
print("- 减少总等待时间：多个请求同时进行")
print("- 提高资源利用率：避免CPU空闲等待I/O")
print("- 更好的用户体验：响应更快")

# 异步请求的注意事项
print("\n异步请求注意事项:")
print("- 线程数量：过多线程可能导致资源竞争")
print("- 错误处理：每个线程需要独立的错误处理")
print("- 结果处理：使用队列等机制安全收集结果")

# 9. 网页抓取基础
print("\n=== 网页抓取基础（WEB SCRAPING BASICS） ===")

from bs4 import BeautifulSoup

try:
    # 获取HTML内容
    print("使用requests获取网页HTML内容...")
    response = requests.get("https://httpbin.org/html")
    print(f"获取网页成功，状态码: {response.status_code}")

    # 使用BeautifulSoup解析HTML
    soup = BeautifulSoup(response.text, "html.parser")
    print("HTML解析成功")

    # 提取文本内容
    title = soup.title.string
    print(f"页面标题: {title}")

    # 提取所有段落
    paragraphs = [p.get_text() for p in soup.find_all("p")]
    print(f"找到段落数量: {len(paragraphs)}")

    # 显示前3个段落的内容
    print("\n前3个段落的内容:")
    for i, p in enumerate(paragraphs[:3], 1):  # 前3个段落
        print(f"  段落 {i}: {p[:50]}...")  # 只显示前50个字符

    # 网页抓取的更多实践
    print("\n网页抓取的进阶用法:")
    # 获取所有链接
    links = soup.find_all("a")
    print(f"找到 {len(links)} 个链接")
    for link in links[:5]:  # 显示前5个链接
        href = link.get("href", "#")
        text = link.get_text("未命名链接")
        print(f"  链接: {text} -> {href}")

    # 获取所有图片
    images = soup.find_all("img")
    print(f"找到 {len(images)} 个图片")
    for img in images:
        src = img.get("src", "")
        alt = img.get("alt", "无描述图片")
        print(f"  图片: {alt} -> {src}")

except requests.exceptions.RequestException as e:
    print(f"网页请求失败: {e}")
except ImportError:
    print("未安装BeautifulSoup4。请安装: pip install beautifulsoup4")
    print("或者使用conda安装: conda install beautifulsoup4")
except Exception as e:
    print(f"网页抓取过程中发生错误: {e}")

# 网页抓取的最佳实践
print("\n网页抓取的最佳实践:")
print("1. 尊重robots.txt")
print("2. 设置合适的User-Agent")
print("3. 控制请求频率，避免被封禁")
print("4. 处理异常情况")
print("5. 使用会话管理保持状态")
print("6. 合理使用代理IP")
print("7. 数据清洗和验证")

# 10. API速率限制
print("\n=== API速率限制（API RATE LIMITING） ===")

class RateLimitedClient:
    """
    速率限制客户端 - 控制API请求频率，避免超过API限制
    """
    def __init__(self, max_requests=10, time_window=60):
        """
        初始化速率限制客户端
        参数:
            max_requests: 时间窗口内最大请求数
            time_window: 时间窗口长度（秒）
        """
        self.max_requests = max_requests
        self.time_window = time_window
        self.requests = []  # 记录请求时间
        self.session = requests.Session()  # 使用会话保持连接

    def request(self, method, url, **kwargs):
        """
        发送请求并应用速率限制
        参数:
            method: HTTP方法（GET, POST等）
            url: 请求URL
            **kwargs: 其他请求参数
        返回:
            Response对象
        """
        # 检查是否超过速率限制
        now = time.time()
        # 清理过期的请求记录
        self.requests = [req_time for req_time in self.requests
                        if now - req_time < self.time_window]

        # 如果超过限制，等待直到下一个时间窗口
        if len(self.requests) >= self.max_requests:
            sleep_time = self.time_window - (now - self.requests[0])
            print(f"达到速率限制。等待 {sleep_time:.2f} 秒...")
            time.sleep(sleep_time)
            self.requests = []  # 重置请求记录

        # 发送请求
        response = self.session.request(method, url, **kwargs)
        # 记录请求时间
        self.requests.append(now)

        return response

# 测试速率限制
print("测试速率限制客户端...")
# 配置：每10秒最多5个请求
client = RateLimitedClient(max_requests=5, time_window=10)
urls = [f"https://jsonplaceholder.typicode.com/posts/{i}" for i in range(1, 8)]

print("发送多个测试请求...")
for i, url in enumerate(urls):
    print(f"\n请求 {i+1}/{len(urls)}: {url}")
    try:
        # 发送请求
        response = client.request("GET", url)
        print(f"  请求成功，状态码: {response.status_code}")
        print(f"  响应时间: {response.elapsed.total_seconds():.2f}秒")
    except requests.exceptions.RequestException as e:
        print(f"  请求失败: {e}")

# 速率限制的不同实现方式
print("\n速率限制的实现策略:")
print("1. 固定窗口计数器")
print("   - 简单实现")
print("   - 可能突刺问题（窗口结束和开始时可能有大量请求）")
print("2. 滑动窗口计数器")
print("   - 更精确的速率控制")
print("   - 实现复杂度较高")
print("3. 令牌桶算法")
print("   - 更平滑的速率控制")
print("   - 允许突发流量")
print("4. 漏桶算法")
print("   - 严格限制速率")
print("   - 不允许突发流量")

# 11. 处理重定向
print("\n=== 处理重定向（HANDLING REDIRECTS） ===")

# 跟随重定向（默认行为）
print("测试跟随重定向...")
try:
    # allow_redirects=True（默认）：自动跟随重定向
    response = requests.get(
        "https://httpbin.org/redirect/2",  # 这个URL会重定向2次
        allow_redirects=True,
        timeout=5
    )
    print(f"最终URL（重定向后）: {response.url}")
    print(f"重定向次数: {len(response.history)}")
    print("重定向历史:")
    for i, redirect in enumerate(response.history):
        print(f"  重定向 {i+1}: {redirect.status_code} -> {redirect.url}")
    print(f"最终状态码: {response.status_code}")
except requests.exceptions.RequestException as e:
    print(f"重定向请求失败: {e}")

# 禁用重定向
print("\n测试禁用重定向...")
try:
    # allow_redirects=False：不跟随重定向
    response = requests.get(
        "https://httpbin.org/redirect/1",  # 这个URL会重定向1次
        allow_redirects=False
    )
    print(f"重定向响应状态码: {response.status_code}")
    print(f"重定向目标URL: {response.headers['Location']}")
    print("服务器返回了重定向响应，但我们没有跟随")

    # 使用历史记录访问重定向的目标
    if response.history:
        print(f"重定向历史长度: {len(response.history)}")

except requests.exceptions.RequestException as e:
    print(f"禁用重定向的请求失败: {e}")
except KeyError:
    print("响应中没有Location头（可能不是重定向响应）")

# 重定向的类型
print("\n重定向的类型:")
print("1. 301 Moved Permanently - 永久重定向")
print("   - 浏览器会缓存这个重定向")
print("   - SEO：权重会传递到新URL")
print("2. 302 Found - 临时重定向")
print("   - 不会缓存")
print("   - 原始URL可能在未来恢复")
print("3. 303 See Other - GET请求重定向")
print("   - 总是使用GET方法")
print("4. 307 Temporary Redirect - 临时重定向")
print("   - 保持原始HTTP方法")
print("5. 308 Permanent Redirect - 永久重定向")
print("   - 保持原始HTTP方法")

# 重定向的安全考虑
print("\n重定向的安全考虑:")
print("1. 防止开放重定向（Open Redirect）")
print("   - 验证重定向的目标URL")
print("2. 限制重定向次数")
print("   - 防止重定向循环")
print("3. HTTPS升级")
print("   - 从HTTP自动重定向到HTTPS")

# 12. 会话与Cookie管理
print("\n=== 会话与Cookie管理（REQUEST SESSION WITH COOKIES） ===")

# 创建会话
session = requests.Session()
print("创建新的会话")

# 设置Cookie
print("设置Cookie到会话...")
cookies = {
    "session_id": "12345",  # 会话ID
    "user_id": "67890",     # 用户ID
    "preferences": "dark"   # 用户偏好设置
}
# 将Cookie添加到会话
session.cookies.update(cookies)
print(f"设置的Cookie: {session.cookies.get_dict()}")

# 使用Cookie发送请求
print("使用Cookie发送请求...")
try:
    # 发送请求到需要Cookie的端点
    response = session.get("https://httpbin.org/cookies")
    print(f"服务器返回的Cookie: {response.json()}")
    print("证明Cookie成功发送到服务器")

    # 检查会话中的Cookie
    print(f"\n会话当前持有的Cookie: {session.cookies.get_dict()}")

    # 添加新的Cookie
    print("\n添加新的Cookie...")
    session.cookies.set("last_visit", "2026-04-30")
    print(f"添加后的Cookie: {session.cookies.get_dict()}")

    # 删除特定Cookie
    print("\n删除特定Cookie...")
    if session.cookies.get("session_id"):
        del session.cookies["session_id"]
        print("已删除session_id Cookie")
        print(f"剩余Cookie: {session.cookies.get_dict()}")

    # 清空所有Cookie
    print("\n清空所有Cookie...")
    session.cookies.clear()
    print("所有Cookie已清空")
    print(f"清空后的Cookie: {session.cookies.get_dict()}")

    # Cookie的持久化
    print("\nCookie的持久化测试...")
    # 重新设置Cookie
    session.cookies.update(cookies)
    # 发送多个请求，Cookie会保持
    response1 = session.get("https://httpbin.org/cookies")
    response2 = session.get("https://httpbin.org/cookies")
    print(f"多个请求后Cookie仍然有效: {response1.json()}")

except requests.exceptions.RequestException as e:
    print(f"请求失败: {e}")

# Cookie的高级用法
print("\nCookie的高级用法:")
print("1. 设置Cookie过期时间")
print("   - session.cookies.set('name', 'value', expires=timestamp)")
print("2. 设置Cookie域名和路径")
print("   - session.cookies.set('name', 'value', domain='.example.com', path='/')")
print("3. 设置Cookie的安全标志")
print("   - secure=True: 只通过HTTPS传输")
print("   - httponly=True: 防止JavaScript访问")
print("4. 跨站Cookie")
print("   - SameSite属性：Strict/Lax/None")

# 会话Cookie与持久化Cookie的区别
print("\nCookie类型:")
print("- 会话Cookie: 浏览器关闭时删除")
print("- 持久化Cookie: 设置过期时间，长期保存")

print("\n=== END OF HTTP REQUESTS EXAMPLES ===")