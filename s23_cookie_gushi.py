import requests



# 获取网页源码
# 个人主页的url
url = 'https://so.gushiwen.cn/user/login.aspx?from=http://so.gushiwen.cn/user/collect.aspx'
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0'}
response = requests.get(url=url, headers=headers)
content = response.text
# 此处拿到的网页只能得到登陆页面的源码，不能进入个人主页
# print(content)
# with open('gushiwen1.html','w',encoding='utf-8') as fp:
#     fp.write(content)
#

# 将数据填充入登录页面进行登录，同时要获得隐藏域的数据
# 以下是我们登录需要的数据
# __VIEWSTATE: 93mKKUU/YXjg7pHcKT1MMucQrFqFgrfy5CTyLxXL5c97/qNdp1esBaAxj1vCV2Pll3LfBcss/+Nfq8Eal3tH2DeQsf0VX8dCZmxcYL/8iNVNdWSHMAv8APFyO8KacQ209PcTpN29F0SbIjKEvfIodHSA/HY=
# __VIEWSTATEGENERATOR: C93BE1AE
# from: http://so.gushiwen.cn/user/collect.aspx
# email: 15038723546
# pwd: 1234445545
# code: XM04
# denglu: 登录

# 获取隐藏域数据
# 解析源码 获取 __VIEWSTATE __VIEWSTATEGENERATOR
from bs4 import BeautifulSoup
soup = BeautifulSoup(content,'lxml')
viewstate = soup.select('#__VIEWSTATE')[0].attrs.get('value')
viewstategenerator = soup.select('#__VIEWSTATEGENERATOR')[0].attrs.get('value')
# print(viewstate)
# print(viewstategenerator)

# 获取验证码图片
code = soup.select('#imgCode')[0].attrs.get('src')
# 获取了验证码的src路径，然后进行下载路径拼接
# print(code)
code_url = 'https://so.gushiwen.cn' + code
# print(code_url)


# 此时不能使用requests的get或者post方法，因为两次数据请求验证码会刷新
# 使用session解决验证码前后刷新的问题
session =requests.session()
response_code = session.get(code_url)
content_code = response_code.content
# 这里要使用图片的二进制数据
with open('code.jpg','wb') as fp:
    fp.write(content_code)


#开始测试
code_name = input("输入验证码：")

data_post = {
'__VIEWSTATE':viewstate,
'__VIEWSTATEGENERATOR':viewstategenerator,
'from': 'http://so.gushiwen.cn/user/collect.aspx',
'email': '15038723546',
'pwd':'whk15038723546',
'code':code_name,
'denglu':' 登录',
}

response_post = session.post(url=url,headers=headers,data=data_post)
content_post = response_post.text
# 获取我的主页的源码
with open('gushiwen.html','w',encoding='utf-8') as fp:
    fp.write(content_post)