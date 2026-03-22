import json
import jsonpath
import urllib.request


url = 'https://dianying.taobao.com/index.htm?spm=a1z21.3046609.city.33.49b5112aO32nXk&n_s=new&city=110100'

headers = {'Accept': 'application/json'}

request = urllib.request.Request(url=url, headers=headers)

response = urllib.request.urlopen(request)

content = response.read().decode('utf-8')



