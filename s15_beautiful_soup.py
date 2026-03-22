from bs4 import BeautifulSoup

# 解析本地文件
# beautifulsooup打开文件默认为gbk,需要转成utf-8
soup = BeautifulSoup(open('bslearning.html',encoding='utf-8'),'lxml')

# 基本语法
# 根据标签名字查找节点:找到的是第一个符合条件的数据
print(soup.a)
# atts获取标签的属性和属性值
print(soup.a.attrs)
# print(soup)
# bs4的一些函数
# find:返回第一个符合条件的
print(soup.find('a'))
print(soup.find('a',title='a2'))
print(soup.find('a',id='ha'))
print(soup.find('li',class_='ho'))


# find_all:返回所有符合条件的
# 获取多个标签的数据需要使用[]
print(soup.find_all('li',limit=2))
print(soup.find_all('li'))
print(soup.find_all('a'))
print(".............................................................")
print(soup.find_all(['a','li']))

# select
# select方法返回的是一个列表,并且会返回多个数据
print(soup.select('a'))
# 可以通过.表示class  类选择器   #表示id  id选择器
print(soup.select('.ho'))
print(soup.select('#lishi'))
# li中有标签的
print(soup.select('li[id]'))
print(soup.select('li[id="lishi"]'))
obj = soup.select('#lishi')[0]
print("================================")
print(obj)
print(obj.string)
#string是一对标签之间的内容
print(obj.get_text())
# name是标签的名字
print(obj.name)
print(obj.attrs)
# 获取标签的属性值
print(obj.attrs.get('class'))
print(obj.attrs.get('id'))

