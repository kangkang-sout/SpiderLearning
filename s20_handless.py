from selenium import webdriver
from selenium.webdriver.chrome.options import  Options

def handless_browser():
    chrome_options = Options()
    chrome_options.add_argument('--headless')
    chrome_options.add_argument('--disable-gpu')

#     设置path：浏览器的本地地址
    path =r'C:\Program Files\Google\Chrome\Application\chrome.exe'
    chrome_options.binary_location = path
    browser = webdriver.Chrome(chrome_options=chrome_options)
    return browser



if __name__ == '__main__':
    browser = handless_browser()
    url = 'https://www.baidu.com/'
    browser.get(url)
    browser.save_screenshot('baidu.png')