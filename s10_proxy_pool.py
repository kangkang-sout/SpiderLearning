# 代理的基本使用
import urllib.request
import random

proxy_pool=[
    {'http':'20.205.61.143:80'},
    {'http':'20.205.61.143:8123'},
    {'http':'27.79.56.106:10008'},
    {'http':'172.105.22.220:3128'}
]

proxies = random.choice(proxy_pool)
url='http://www.baidu.com/s?wd=ip'
# UA伪装
headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0'}

request = urllib.request.Request(url=url,headers=headers)

# 获取handler对象
handler = urllib.request.ProxyHandler(proxies)

# 获取open对象
opener = urllib.request.build_opener(handler)

# 调用open方法
response = opener.open(request)

content = response.read().decode('utf-8')

print(content)

with open('daili.html','w',encoding='utf-8') as f:
    f.write(content)
