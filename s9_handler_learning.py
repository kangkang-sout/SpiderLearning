# 解决动态Cookie和代理的问题
import urllib

url='https://www.baidu.com'
# UA伪装
headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0'}

request = urllib.request.Request(url=url,headers=headers)

# 获取handler对象
handler = urllib.request.HTTPHandler()

# 获取open对象
opener = urllib.request.build_opener(handler)

# 调用open方法
response = opener.open(request)

content = response.read().decode('utf-8')

print(content)