import requests
url = 'http://www.baidu.com/'

response = requests.get(url=url)

# 一个类型和六个属性
# 以字符串的形式返回网页的源码
response.encoding = 'utf-8'
print(response.text)
# 返回url地址
print(response.url)
# 返回源码的二进制数据
print(response.content)
# 状态码
print(response.status_code)
# 返回头部
print(response.headers)