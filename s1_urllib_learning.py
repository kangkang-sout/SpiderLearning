import urllib.request

# 定义一个url
url ='http://www.baidu.com'



# 模拟浏览器向服务器发送请求
response = urllib.request.urlopen(url)
print(type(response))




# 获取响应中页面的源码
content = response.read()
# read() 返回字节形式的二进制数据

# 将二进制数据转换成字符串（解码）----》decode(content)

content = content.decode('utf-8')

#
# print(content)

