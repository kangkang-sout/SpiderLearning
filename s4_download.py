import urllib.request


# # 下载网页
# url_page='http://www.baidu.com'
# urllib.request.urlretrieve(url_page,'baidu.html')
#
#
# # 下载图片
# url_img=''
# urllib.request.urlretrieve(url_img,filename='lisa.jpg')
#
#
# # 下载视频
# url_video=''
# urllib.request.urlretrieve(url_video,filename='')





# ssl反爬虫
url='https://www.baidu.com'
# UA伪装
headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0'}

# urlopen方法中不能存储字典，所以headers不能直接传入
# 请求对象定制
# 注意参数顺序的影响，尽可能使用赋值传参
request = urllib.request.Request(url=url,headers=headers)

response = urllib.request.urlopen(request)

content = response.read().decode('utf-8')

print(content)