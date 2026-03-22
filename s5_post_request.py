# # post请求
# import urllib.request
#
# url='https://fanyi.baidu.com/sug'
#
# headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0'}
#
# data = {'kw': 'spider'}
# # post请求的参数必须进行编码
# data = urllib.parse.urlencode(data).encode('utf-8')
#
# print(data)
#
# # post请求的参数不会拼接在url后面，get会拼接在url后面
# request = urllib.request.Request(url=url,data=data, headers=headers)
#
# response = urllib.request.urlopen(request)
#
# content = response.read().decode('utf-8')
#
# # print(content)
#
# import json
# # str---->json
# obj = json.loads(content)
# print(obj)


import urllib.request
import urllib.parse

url='https://fanyi.baidu.com/v2transapi?from=en&to=zh'

# cookies是决定因素
headers = {
# 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0',
           'Cookie':'BAIDUID=5EE467E8BBC213326F8133FF901D2901:FG=1; BAIDUID_BFESS=5EE467E8BBC213326F8133FF901D2901:FG=1; __bid_n=18c1e974f6c977629a6636; RT="z=1&dm=baidu.com&si=820c8c4e-98f8-49e7-b1e1-7082dee8fbf0&ss=lpkq62ca&sl=2&tt=186&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ul=18ce&hd=18cv"; ZD_ENTRY=bing; ZFY=p2aGb7F:BV5hJVpV:BhJe:Bd9f2FtC:A:BdHoZeC3cDh1cwE:C; BIDUPSID=5EE467E8BBC213326F8133FF901D2901; PSTM=1701765447; BA_HECTOR=2l00a58k05202k258l0g8k2g1imtoaa1q; BDORZ=B490B5EBF6F3CD402E515D22BCDA1598; PSINO=7; H_PS_PSSID=39713_39739_39779_39786_39704_39683_39679_39840_39903_39909; delPer=0; BCLID=7595708940608715937; BCLID_BFESS=7595708940608715937; BDSFRCVID=x98OJexroG3O1HvqHwrNMHDFwFweG7bTDYrEOwXPsp3LGJLVFdWiEG0Pts1-dEu-S2OOogKKBgOTH4FF_2uxOjjg8UtVJeC6EG0Ptf8g0M5; BDSFRCVID_BFESS=x98OJexroG3O1HvqHwrNMHDFwFweG7bTDYrEOwXPsp3LGJLVFdWiEG0Pts1-dEu-S2OOogKKBgOTH4FF_2uxOjjg8UtVJeC6EG0Ptf8g0M5; H_BDCLCKID_SF=tRAOoC_-tDvDqTrP-trf5DCShUFsaM5WB2Q-XPoO3KOchqnCKf7bKl0Iy-Ol-M5f5mkf3fbgy4op8P3y0bb2DUA1y4vp0t3U2mTxoUJ2-KDVeh5Gqq-KXU4ebPRi3tb9Qg-JKqQ7tt5W8ncFbT7l5hKpbt-q0x-jLTnhVn0MBCK0hD89DjKKD6PVKgTa54cbb4o2WbCQMIIW8pcN2b5oQTtgDt7qbxvf-eouapbIbhQbeq06-lOUWJDkXpJvQnJjt2JxaqRC3JbRjq5jDh3MKToDb-oteltHB2Oy0hvc0J3cShPmQxjrDRLbXU6BK5vPbNcZ0l8K3l02V-bIe-t2XjQh-p52f6_HtbKO3D; H_BDCLCKID_SF_BFESS=tRAOoC_-tDvDqTrP-trf5DCShUFsaM5WB2Q-XPoO3KOchqnCKf7bKl0Iy-Ol-M5f5mkf3fbgy4op8P3y0bb2DUA1y4vp0t3U2mTxoUJ2-KDVeh5Gqq-KXU4ebPRi3tb9Qg-JKqQ7tt5W8ncFbT7l5hKpbt-q0x-jLTnhVn0MBCK0hD89DjKKD6PVKgTa54cbb4o2WbCQMIIW8pcN2b5oQTtgDt7qbxvf-eouapbIbhQbeq06-lOUWJDkXpJvQnJjt2JxaqRC3JbRjq5jDh3MKToDb-oteltHB2Oy0hvc0J3cShPmQxjrDRLbXU6BK5vPbNcZ0l8K3l02V-bIe-t2XjQh-p52f6_HtbKO3D; REALTIME_TRANS_SWITCH=1; FANYI_WORD_SWITCH=1; HISTORY_SWITCH=1; SOUND_SPD_SWITCH=1; SOUND_PREFER_SWITCH=1; Hm_lvt_64ecd82404c51e03dc91cb9e8c025574=1701769339; Hm_lpvt_64ecd82404c51e03dc91cb9e8c025574=1701769339; ab_sr=1.0.1_NzllZDBlOTg4NTczZWMxNDhmNmYyZTI0ZmQ0NmU3MjU2YTVmYThmMTFhYTc1NWRkNjE0M2Y4NGYzNmI2ZTEzMjI3YjI1MDAxNWM5YzQ4ZTJkOTFmMjgwNzYxNTczMGU0YTIwYmIzNzZkMGZlYjFhYWQ2MjQzMTMyMGY3YWZjM2Y4ZGM3ZWE1ZTdkZDEwMDcyYTIxMzI2ODgxYWI2YjQ4Yw=='}

data = {'from':'en','to':'zh','query':'love','transtype':'realtime','simple_means_flag':'3','sign':'198772.518981','token':'5483bfa652979b41f99c90d91f3de875d','domain':'common'}

data = urllib.parse.urlencode(data).encode('utf-8')

request = urllib.request.Request(url,data,headers)

response = urllib.request.urlopen(request)

content = response.read().decode('utf-8')

print(content)

import  json
obj = json.loads(content)
print(obj)



# open方法默认使用gbk编码，想保存汉字需要在open方法中指定utf-8
# fp = open('douban.json','w',encoding='utf-8')
# fp = write(content)