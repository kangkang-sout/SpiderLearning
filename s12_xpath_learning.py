# 获取网页源码
import urllib.request

url = 'https://www.baidu.com/'

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0'}

request = urllib.request.Request(url=url,headers=headers)

response = urllib.request.urlopen(request)

content = response.read().decode('utf-8')

# 解析html文件
from lxml import etree

tree = etree.HTML(content)

# 打印解析内容
string = tree.xpath("//input[@id='su']/@value")

print(string)