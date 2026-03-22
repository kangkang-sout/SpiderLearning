import urllib.request
import urllib.parse



# url = 'https://www.baidu.com/s?wd='
#
# # unicode编码
# name = urllib.parse.quote('周杰伦')
#
# url = url + name
#
# headers = {'Users-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0'}
#
# request = urllib.request.Request(url=url, headers=headers)
#
# response = urllib.request.urlopen(request)
#
# content = response.read().decode('utf-8')
#
# print(content)




# urlencode 多个参数的场景
# import urllib.parse

data={
'name':'周杰伦',
'sex':'男'
}

new_data =urllib.parse.urlencode(data)
print(new_data)
# name=%E5%91%A8%E6%9D%B0%E4%BC%A6&sex=%E7%94%B7

