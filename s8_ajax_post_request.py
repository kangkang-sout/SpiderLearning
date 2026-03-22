import urllib.parse
import urllib.request
import json

# 微博的反爬手段：登录页面和目标页面使用不同的编码方式
# 解决方案：越过登录页面直接进入目标页面，需要使用Cookie，它包含登录信息

url = 'https://weibo.cn/account/customize/?from=home&st=6a467b'
headers = {
'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0',
'Cookie':'SUB=_2A25IaQxDDeRhGeBL41EQ8SnMzz6IHXVrBwGLrDV6PUJbkdAGLVjjkW1NRsQS3gmYHP02LhEYyLkITGBW8H5j8O6F; SCF=AkuIYEdDAHzHMbMerYZ7K3qyFi1puGCCUy5nWfohYHTdUM7CMnZdH0IQpTckXDLRNZbkfBc-rSQwuADeIY4pGKQ.; _T_WM=f0ff6d8e3dcbb618a9d084b698981759',
'Referer':'https://weibo.cn/?tf=5_009'
}

request = urllib.request.Request(url=url,headers=headers)
response = urllib.request.urlopen(request)
content = response.read().decode('utf-8')
print(content)
print(response.geturl())

with open('weibo.html','w',encoding='utf-8') as f:
    f.write(content)


