import urllib.parse
import urllib.request

def create_request(page):
    url = 'https://movie.douban.com/j/chart/toop_list?type=5&interval_id=100%3A90&action=&'
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0'}
    data = {
        'start': (page-1)*20,
        'limit': 20
    }
    data = urllib.parse.urlencode(data)
    url = url +data
    print(url)
    request = urllib.request.Request(url=url,data=data,headers=headers)
    return request

def get_response(request):
    response = urllib.request.urlopen(request)
    content = response.read().decode('utf-8')
    return content

import json
def download_file(content,page):
    with open('page'+str(page)+'.json','w',encoding='utf-8') as f:
        f.write(json.loads(content))




if __name__ == '__main__':
    start_page = int(input())
    end_page = int(input())
    for page in range(start_page, end_page+1):
        request = create_request(page)
        content = get_response(request)
        download_file(content,page)



