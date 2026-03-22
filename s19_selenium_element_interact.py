from selenium import webdriver
path = 'chromedriver.exe'
browser = webdriver.Chrome(path)
url = 'https://www.baidu.com'
browser.get(url)


import time
time.sleep(2)


# 获取文本框对象
input = browser.find_element_by_id('kw')
print(input)

# 在文本框输入内容
input.send_keys('周杰伦')

time.sleep(2)

# 点击按钮
button = browser.find_element_by_id('su')
button.click()
time.sleep(2)

# 划到页面底部
js_buttom = 'document.documentElement.scrollTop = 100000'
browser.execute_script(js_buttom)
time.sleep(2)

# 获取下一页的按钮
next = browser.find_element_by_xpath("//a[@class='n']")
next.click()
time.sleep(2)

# 后退
browser.back()
time.sleep(2)
# 前进
browser.forward()



