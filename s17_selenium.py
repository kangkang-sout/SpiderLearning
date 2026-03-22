from selenium import webdriver
# 创建浏览器操作对象
path = 'chromedriver.exe'
# option = webdriver.ChromeOptions()
# option.binary_location="E:\Windows\myApp\Google\Chrome\Application\chrome.exe"

url = 'https://www.jd.com'
browser = webdriver.Chrome()
browser.get(url)

content = browser.page_source
print(content)

