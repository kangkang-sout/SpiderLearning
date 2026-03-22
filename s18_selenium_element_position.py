from selenium import webdriver

path = 'chromedriver.exe'

browser = webdriver.Chrome(path)
url = 'https://www.baidu.com'
# 获取页面内容
browser.get(url)

# 元素定位
# 根据id找到对象
button = browser.find_element_by_id('su')
print(button)
# 根据name找到对象
button = browser.find_element_by_name('wd')
print(button)


#
button = browser.find_element_by_xpath('//input[@id="su"]')
print(button)

button = browser.find_elements_by_xpath('//input[@id="su"]')
print(button)