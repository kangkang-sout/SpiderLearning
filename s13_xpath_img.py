# 请求对象的定制
import urllib.request
from lxml import etree



def create_request(page):
    if page==1:
        url = 'https://sc.chinaz.com/tupian/qinglvtupian.html'
    else:
        url = 'https://sc.chinaz.com/tupian/qinglvtupian_'+str(page)+'.html'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0',
        'Cookie': 'cz_statistics_visitor=9836165f-31d5-2ae7-cbab-05dd90bbda98; Hm_lvt_398913ed58c9e7dfe9695953fb7b6799=1701845528; Hm_lpvt_398913ed58c9e7dfe9695953fb7b6799=1701846617',
               }
    request = urllib.request.Request(url=url, headers=headers)
    return request

def get_request(request):
    # 获取网页源码
    response = urllib.request.urlopen(request)
    content = response.read().decode('utf-8')
    return content

# 下载
def down_load(content):
    #     下载图片
    #     urllib.request.urlretrieve('图片地址','文件的名字')
    tree = etree.HTML(content)
    name_list = tree.xpath('//div[@class="container"]//div/img/@alt')
    src_list = tree.xpath('//div[@class="container"]//div/img/@data-original')
    # print(src_list)
    # print(len(name_list),len(src_list))
    for i in range(len(name_list)):
        name = name_list[i]
        src = src_list[i]
        url = "https:" + src
        urllib.request.urlretrieve(url=url,filename='./picture/'+name+'.jpg')


if __name__ =='__main__':
    start_page = int(input())
    end_page = int(input())
    for page in range(start_page, end_page+1):
        request = create_request(page)
        content = get_request(request)
        down_load(content)