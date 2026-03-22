# 获取网页源码
from lxml import etree
from selenium import webdriver
import time
import urllib.request
path = 'chromedriver.exe'
browser = webdriver.Chrome(path)

url = 'https://you.ctrip.com/sight/nanyang591/61343.html'
browser.get(url)

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0',
           'Cookie':'UBT_VID=1702042602530.54a28ZsylchY; MKT_CKID=1702042602743.co027.c8t6; MKT_CKID_LMT=1702042602744; GUID=09031116317490370612; _RF1=116.1.3.201; _RSG=xraEzg8mK2AbPtA8l7Prx9; _RDG=28cfd4755f49ff275e0e8984ccd1ccb842; _RGUID=a094c08a-bd3a-4d7b-9ef5-647bc82b7665; MKT_Pagesource=PC; nfes_isSupportWebP=1; Hm_lvt_e4211314613fcf074540918eb10eeecb=1702042609; nfes_isSupportWebP=1; Session=smartlinkcode=U130727&smartlinklanguage=zh&SmartLinkKeyWord=&SmartLinkQuary=&SmartLinkHost=; Union=AllianceID=4902&SID=130727&OUID=&createtime=1702042611&Expires=1702647410914; ASP.NET_SessionSvc=MTAuNjEuMjIuMjUwfDkwOTB8amlucWlhb3xkZWZhdWx0fDE2OTQxNDE0MTMwMTI; Hm_lpvt_e4211314613fcf074540918eb10eeecb=1702042660; _ubtstatus=%7B%22vid%22%3A%221702042602530.54a28ZsylchY%22%2C%22sid%22%3A1%2C%22pvid%22%3A8%2C%22pid%22%3A290546%7D; _bfaStatusPVSend=1; _bfi=p1%3D290546%26p2%3Dundefined%26v1%3D8%26v2%3D7; _bfaStatus=success; _pd=%7B%22_o%22%3A57%2C%22s%22%3A809%2C%22_s%22%3A0%7D; _jzqco=%7C%7C%7C%7C1702042602942%7C1.973485005.1702042602742.1702042682057.1702042900875.1702042682057.1702042900875.undefined.0.0.10.10; _bfa=1.1702042602530.54a28ZsylchY.1.1702042897515.1702042941105.1.10.290510'}

request = urllib.request.Request(url=url,headers=headers)

response = urllib.request.urlopen(request)

content = response.read().decode('utf-8')

# 解析html文件

tree = etree.HTML(content)

# 打印解析内容


for i in range(1):
    for i in range(5):
        string = tree.xpath("//div[@id='commentModule']/div[@class='commentList']/div[@class='commentItem'][%s]//div[@class='commentDetail']/text()" % (
                        i + 1))
        string = string[0]
        with open('comment.json','a',encoding='utf-8') as fp:
            fp.write(str(string))
    button = browser.find_element_by_xpath("//div[@id='commentModule']/div[@class='myPagination']/ul[@class='ant-pagination']/li[@class='ant-pagination-next']/span[@class='ant-pagination-item-comment']/a")
    button.click()
    time.sleep(2)