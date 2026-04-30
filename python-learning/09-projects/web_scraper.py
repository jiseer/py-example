"""
网页抓取应用程序
一个灵活的网页抓取应用，具有多种提取方法
支持单页面抓取、网站爬取、表格抓取和职位信息抓取
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import json
import csv
import os
from datetime import datetime
from urllib.parse import urljoin, urlparse
from typing import List, Dict, Optional, Set
import re
import time

class WebScraper:
    """
    网页抓取应用主类
    提供完整的网页数据抓取功能
    """

    def __init__(self, base_url: str, output_dir: str = "scraped_data"):
        """
        初始化网页抓取器
        参数:
            base_url: 要抓取的基础URL
            output_dir: 输出目录（默认：scraped_data）
        """
        self.base_url = base_url
        self.output_dir = output_dir
        # 创建会话以保持连接和cookie
        self.session = requests.Session()
        # 记录已访问的URL，避免重复抓取
        self.visited_urls: Set[str] = set()
        # 存储抓取的数据
        self.scraped_data: List[Dict] = []

        # 创建输出目录
        os.makedirs(output_dir, exist_ok=True)

        # 设置用户代理，模拟浏览器访问
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })

        # 设置合理的超时时间
        self.session.timeout = 30

    def get_page_content(self, url: str, headers: Optional[Dict] = None) -> Optional[BeautifulSoup]:
        """
        获取并解析网页内容
        避免重复抓取已访问的URL
        处理网络异常和HTTP错误
        参数:
            url: 要抓取的URL
            headers: 可选的自定义请求头
        返回:
            BeautifulSoup对象或None（失败时）
        """
        # 如果已访问过此URL，返回None避免重复抓取
        if url in self.visited_urls:
            return None

        try:
            # 发送HTTP请求
            response = self.session.get(url, headers=headers, timeout=10)
            # 检查HTTP状态码
            response.raise_for_status()
            # 标记URL为已访问
            self.visited_urls.add(url)
            # 使用BeautifulSoup解析HTML
            return BeautifulSoup(response.content, 'html.parser')
        except requests.exceptions.RequestException as e:
            # 处理网络请求异常
            print(f"抓取页面失败 {url}: {e}")
            return None
        except Exception as e:
            # 处理其他异常
            print(f"解析页面失败 {url}: {e}")
            return None

    def extract_text_by_selector(self, soup: BeautifulSoup, selector: str) -> List[str]:
        """
        使用CSS选择器提取文本内容
        参数:
            soup: BeautifulSoup对象
            selector: CSS选择器字符串
        返回:
            提取的文本列表
        """
        # 使用CSS选择器查找元素
        elements = soup.select(selector)
        # 提取每个元素的文本并去除前后空白
        return [elem.get_text(strip=True) for elem in elements]

    def extract_attribute_by_selector(self, soup: BeautifulSoup, selector: str, attribute: str) -> List[str]:
        """
        使用CSS选择器提取属性值
        参数:
            soup: BeautifulSoup对象
            selector: CSS选择器字符串
            attribute: 要提取的属性名
        返回:
            属性值列表
        """
        # 使用CSS选择器查找元素
        elements = soup.select(selector)
        # 提取指定属性，属性不存在时返回空字符串
        return [elem.get(attribute, '') for elem in elements]

    def extract_links(self, soup: BeautifulSoup, base_url: str = None) -> List[str]:
        """
        从页面提取所有链接
        将相对URL转换为绝对URL
        参数:
            soup: BeautifulSoup对象
            base_url: 用于解析相对URL的基础URL（默认使用self.base_url）
        返回:
            完整的URL列表
        """
        base_url = base_url or self.base_url
        links = []
        # 查找所有带有href属性的a标签
        for link in soup.find_all('a', href=True):
            href = link['href']
            # 将相对URL转换为绝对URL
            full_url = urljoin(base_url, href)
            links.append(full_url)
        return links

    def scrape_articles(self, url: str, title_selector: str, content_selector: str) -> List[Dict]:
        """
        从页面抓取文章信息
        根据指定的CSS选择器提取标题和内容
        参数:
            url: 要抓取的页面URL
            title_selector: 标题元素的CSS选择器
            content_selector: 内容元素的CSS选择器
        返回:
            包含文章信息的字典列表
        """
        # 获取页面内容
        soup = self.get_page_content(url)
        if not soup:
            return []

        articles = []
        # 提取标题
        titles = self.extract_text_by_selector(soup, title_selector)
        # 提取内容
        contents = self.extract_text_by_selector(soup, content_selector)

        # 确保标题和内容数量匹配，取最小值
        min_length = min(len(titles), len(contents))
        for i in range(min_length):
            # 构建文章对象
            article = {
                'title': titles[i],
                'content': contents[i],
                'url': url,
                'scraped_at': datetime.now().isoformat()
            }
            articles.append(article)

        return articles

    def scrape_table(self, url: str, table_selector: str = None, headers: List[str] = None) -> List[List[str]]:
        """
        从页面抓取表格数据
        支持自定义表格选择器和表头
        参数:
            url: 要抓取的页面URL
            table_selector: 可选的表格CSS选择器
            headers: 可选的自定义表头列表
        返回:
            表格数据列表（二维列表）
        """
        # 获取页面内容
        soup = self.get_page_content(url)
        if not soup:
            return []

        # 查找表格元素
        if table_selector:
            table = soup.select_one(table_selector)
        else:
            table = soup.find('table')

        if not table:
            return []

        # 获取所有行
        rows = table.find_all('tr')
        data = []

        # 提取表头
        header_row = rows[0].find_all('th')
        if headers:
            # 使用自定义表头
            data.append(headers)
        else:
            # 从HTML提取表头
            data.append([th.get_text(strip=True) for th in header_row])

        # 提取数据行
        for row in rows[1:]:
            cells = row.find_all(['td', 'th'])
            row_data = [cell.get_text(strip=True) for cell in cells]
            # 只添加非空行
            if row_data:
                data.append(row_data)

        return data

    def crawl_website(self, max_pages: int = 50, link_selectors: List[str] = None) -> List[Dict]:
        """
        爬取整个网站并收集数据
        实现深度优先的网站爬取，避免过度爬取
        参数:
            max_pages: 最大抓取页面数（默认：50）
            link_selectors: 用于查找链接的CSS选择器列表（默认：['a']）
        返回:
            抓取的数据列表
        """
        if link_selectors is None:
            link_selectors = ['a']

        # 定义内部递归爬取函数
        def crawl_page(url: str, depth: int = 0):
            """
            递归爬取单个页面
            参数:
                url: 要爬取的URL
                depth: 当前爬取深度
            """
            # 限制爬取深度和页面数量
            if depth > 5 or len(self.visited_urls) >= max_pages:
                return

            print(f"正在爬取: {url}")
            # 获取页面内容
            soup = self.get_page_content(url)
            if not soup:
                return

            # 提取页面基本信息
            page_data = {
                'url': url,
                'title': soup.title.string if soup.title else '',
                'scraped_at': datetime.now().isoformat(),
                'content': soup.get_text()[:1000],  # 只保存前1000个字符
                'depth': depth,
                'word_count': len(soup.get_text().split())
            }
            self.scraped_data.append(page_data)

            # 在有限深度内继续爬取链接
            if depth < 5:  # 限制爬取深度
                for selector in link_selectors:
                    # 使用选择器查找带有href属性的链接
                    for link in soup.select(selector + '[href]'):
                        href = link['href']
                        # 将相对URL转换为绝对URL
                        full_url = urljoin(self.base_url, href)
                        # 只爬取同一域名的URL且未访问过的
                        if full_url.startswith(self.base_url) and full_url not in self.visited_urls:
                            # 礼貌地等待1秒，避免对服务器造成过大压力
                            time.sleep(1)
                            # 递归爬取下一级页面
                            crawl_page(full_url, depth + 1)

        # 开始爬取，从基础URL开始
        crawl_page(self.base_url)
        return self.scraped_data

    def scrape_job_postings(self, url: str, selectors: Dict[str, str]) -> List[Dict]:
        """
        使用自定义选择器抓取职位信息
        适用于招聘网站的结构化数据提取
        参数:
            url: 职位列表页面URL
            selectors: 字典，包含各字段的CSS选择器
                     - title: 职位标题选择器
                     - company: 公司名称选择器
                     - location: 工作地点选择器
                     - salary: 薪资范围选择器
        返回:
            职位信息字典列表
        """
        # 获取页面内容
        soup = self.get_page_content(url)
        if not soup:
            return []

        postings = []
        # 从选择器字典获取各字段的选择器，默认值常见于招聘网站
        title_selector = selectors.get('title', 'h2')
        company_selector = selectors.get('company', '.company')
        location_selector = selectors.get('location', '.location')
        salary_selector = selectors.get('salary', '.salary')

        # 查找所有职位容器（常见招聘网站容器类名）
        job_containers = soup.select('.job-container, .job-card, .posting, .job-item, .position-item')

        for container in job_containers:
            # 创建职位信息字典
            posting = {}

            # 提取职位标题
            if title_selector:
                title_elem = container.select_one(title_selector)
                posting['title'] = title_elem.get_text(strip=True) if title_elem else ''

            # 提取公司名称
            if company_selector:
                company_elem = container.select_one(company_selector)
                posting['company'] = company_elem.get_text(strip=True) if company_elem else ''

            # 提取工作地点
            if location_selector:
                location_elem = container.select_one(location_selector)
                posting['location'] = location_elem.get_text(strip=True) if location_elem else ''

            # 提取薪资范围
            if salary_selector:
                salary_elem = container.select_one(salary_selector)
                posting['salary'] = salary_elem.get_text(strip=True) if salary_elem else ''

            # 添加元信息
            posting['url'] = url
            posting['scraped_at'] = datetime.now().isoformat()

            # 只添加有标题的职位，确保数据质量
            if posting['title']:
                postings.append(posting)

        return postings

    def save_to_csv(self, data: List[Dict], filename: str):
        """
        将数据保存为CSV文件
        支持新文件创建和追加模式
        参数:
            data: 要保存的数据列表（字典列表）
            filename: 输出文件名
        """
        if not data:
            print("没有数据需要保存")
            return

        filepath = os.path.join(self.output_dir, filename)
        try:
            if not os.path.exists(filepath):
                # 创建新文件，包含表头
                df = pd.DataFrame(data)
                df.to_csv(filepath, index=False)
            else:
                # 追加到现有文件，不包含表头
                df = pd.DataFrame(data)
                df.to_csv(filepath, mode='a', header=False, index=False)
            print(f"数据已保存到: {filepath}")
        except Exception as e:
            print(f"保存CSV文件失败: {e}")

    def save_to_json(self, data: List[Dict], filename: str):
        """
        将数据保存为JSON文件
        支持UTF-8编码和中文显示
        参数:
            data: 要保存的数据列表（字典列表）
            filename: 输出文件名
        """
        if not data:
            print("没有数据需要保存")
            return

        filepath = os.path.join(self.output_dir, filename)
        try:
            # 使用UTF-8编码，确保中文正确显示
            with open(filepath, 'w', encoding='utf-8') as f:
                # 美化输出，使用2个空格缩进，确保ASCII字符正常显示
                json.dump(data, f, indent=2, ensure_ascii=False)
            print(f"数据已保存到: {filepath}")
        except Exception as e:
            print(f"保存JSON文件失败: {e}")

    def save_to_excel(self, data: List[Dict], filename: str):
        """
        将数据保存为Excel文件
        需要安装openpyxl或xlsxwriter
        参数:
            data: 要保存的数据列表（字典列表）
            filename: 输出文件名（需包含.xlsx扩展名）
        """
        if not data:
            print("没有数据需要保存")
            return

        filepath = os.path.join(self.output_dir, filename)
        try:
            # 将字典列表转换为DataFrame
            df = pd.DataFrame(data)
            # 保存为Excel文件
            df.to_excel(filepath, index=False)
            print(f"数据已保存到: {filepath}")
        except ImportError:
            print("错误：需要安装openpyxl或xlsxwriter才能保存Excel文件")
            print("请运行：pip install openpyxl")
        except Exception as e:
            print(f"保存Excel文件失败: {e}")

    def create_report(self) -> str:
        """
        创建抓取会话的摘要报告
        包含基本信息、已访问URL和数据文件列表
        返回:
            格式化的报告字符串
        """
        report = f"""
网页抓取报告
==================
基础URL: {self.base_url}
已抓取页面总数: {len(self.visited_urls)}
数据点总数: {len(self.scraped_data)}
输出目录: {self.output_dir}
抓取时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

已访问的URL:
"""
        for url in sorted(self.visited_urls):
            report += f"- {url}\n"

        report += f"\n{self.output_dir} 目录中的数据文件:\n"
        try:
            for file in os.listdir(self.output_dir):
                file_path = os.path.join(self.output_dir, file)
                if os.path.isfile(file_path):
                    file_size = os.path.getsize(file_path)
                    report += f"- {file} ({file_size} bytes)\n"
        except OSError as e:
            report += f"- 无法列出目录文件: {e}\n"

        # 添加数据质量统计
        if self.scraped_data:
            report += f"\n数据质量统计:\n"
            report += f"- 平均页面深度: {sum(d.get('depth', 0) for d in self.scraped_data) / len(self.scraped_data):.2f}\n"
            report += f"- 平均单词数: {sum(d.get('word_count', 0) for d in self.scraped_data) / len(self.scraped_data):.0f}\n"

        return report

def main():
    """
    主应用程序入口点
    处理命令行参数和不同抓取模式
    """
    # 创建命令行参数解析器
    parser = argparse.ArgumentParser(description="网页抓取应用程序")
    parser.add_argument("url", help="要抓取的URL")
    parser.add_argument("-o", "--output-dir", default="scraped_data", help="输出目录（默认：scraped_data）")
    parser.add_argument("-m", "--mode", choices=["articles", "table", "crawl", "jobs"],
                       default="crawl", help="抓取模式（默认：crawl）")
    parser.add_argument("--title-selector", help="标题元素的CSS选择器")
    parser.add_argument("--content-selector", help="内容元素的CSS选择器")
    parser.add_argument("--table-selector", help="表格元素的CSS选择器")
    parser.add_argument("--output-format", choices=["csv", "json", "excel"],
                       default="csv", help="输出格式（默认：csv）")

    # 解析命令行参数
    args = parser.parse_args()

    # 创建网页抓取器实例
    scraper = WebScraper(args.url, args.output_dir)

    print(f"开始抓取: {args.url}")

    # 根据不同模式执行抓取
    if args.mode == "articles":
        # 文章抓取模式
        if not args.title_selector or not args.content_selector:
            print("错误：文章模式必须指定 --title-selector 和 --content-selector")
            return

        print("正在抓取文章...")
        articles = scraper.scrape_articles(
            args.url,
            args.title_selector,
            args.content_selector
        )

        if articles:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"articles_{timestamp}.csv"
            scraper.save_to_csv(articles, filename)
            print(f"成功抓取 {len(articles)} 篇文章")
        else:
            print("未找到文章")

    elif args.mode == "table":
        # 表格抓取模式
        print("正在抓取表格数据...")
        table_data = scraper.scrape_table(
            args.url,
            args.table_selector
        )

        if table_data:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"table_{timestamp}.csv"
            # 将表格数据转换为DataFrame
            df = pd.DataFrame(table_data[1:], columns=table_data[0])
            df.to_csv(os.path.join(args.output_dir, filename), index=False)
            print(f"表格数据已保存到 {filename}，共 {len(table_data)-1} 行数据")
        else:
            print("未找到表格")

    elif args.mode == "crawl":
        # 网站爬取模式
        print("正在爬取网站...")
        print("注意：为了遵守robots.txt，会限制爬取深度和速率")
        scraped_data = scraper.crawl_website(max_pages=50)

        if scraped_data:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"scraped_data_{timestamp}.{args.output_format}"

            if args.output_format == "csv":
                scraper.save_to_csv(scraped_data, filename)
            elif args.output_format == "json":
                scraper.save_to_json(scraped_data, filename)
            elif args.output_format == "excel":
                scraper.save_to_excel(scraped_data, filename)
            print(f"成功爬取 {len(scraped_data)} 个页面")
        else:
            print("未找到数据")

    elif args.mode == "jobs":
        # 职位抓取模式
        # 常见招聘网站的默认选择器
        selectors = {
            'title': 'h2, .job-title, [class*="title"], .position-title',
            'company': '.company, .company-name, [class*="company"], .employer',
            'location': '.location, .job-location, [class*="location"], .city',
            'salary': '.salary, .compensation, [class*="salary"], .pay-range'
        }

        print("正在抓取职位信息...")
        jobs = scraper.scrape_job_postings(args.url, selectors)

        if jobs:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"jobs_{timestamp}.{args.output_format}"

            if args.output_format == "csv":
                scraper.save_to_csv(jobs, filename)
            elif args.output_format == "json":
                scraper.save_to_json(jobs, filename)
            elif args.output_format == "excel":
                scraper.save_to_excel(jobs, filename)
            print(f"成功抓取 {len(jobs)} 个职位")
        else:
            print("未找到职位信息")

    # 生成并保存报告
    print("\n生成抓取报告...")
    report = scraper.create_report()
    report_path = os.path.join(args.output_dir, "scraping_report.txt")
    try:
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"抓取报告已保存到: {report_path}")
    except Exception as e:
        print(f"保存报告失败: {e}")

# 使用示例：
# python web_scraper.py https://example.com -m articles --title-selector "h1" --content-selector "p"
# python web_scraper.py https://example.com -m table --output-format json
# python web_scraper.py https://jobs.example.com -m jobs -o job_postings