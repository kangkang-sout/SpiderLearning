import urllib.request

url='http://www.baidu.com'

response = urllib.request.urlopen(url)

# 一个类型和六个方法
# response是HTTPresponse类型
print(type(response))


# content = response.read(5)
# 读5个字节

# content = response.readline()
# 读取一行

# content = response.readlines()
# 按行读取，读完为止

# 返回状态码 200为期待值
print(response.getcode())

# 返回url地址
print(response.geturl())
# 返回响应头
print(response.getheaders())

