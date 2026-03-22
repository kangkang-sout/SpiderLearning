import urllib.request
from bs4 import BeautifulSoup



url = 'https://www.starbucks.com.cn/'

headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0'}


request = urllib.request.Request(url=url, headers=headers)

response =urllib.request.urlopen(request)

content = response.read().decode('utf-8')
print(content)
print("---------------------------------------------------------------------------------------------------")

soup = BeautifulSoup(content,'lxml')

# /html[@id='black']/body[@class='lang-zh page-front chrome non-logged-in']/div[@id='app-view-wrapper']/section[@id='content']/section[@class='hero']/div[@class='carousel-home slick-initialized slick-slider']/div[@class='slick-list draggable']/div[@class='slick-track']/div[@class='slick-slide slick-current slick-active']/a[@class='block relative']/img[@class='carousel-image tablet-block mobile-hidden']/@src

name_list = soup.select('img')
for i in name_list:
    if i.attrs.get('src') is not None:
        print(i.attrs.get('src'))