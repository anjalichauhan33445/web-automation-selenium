from selenium import webdriver

from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.add_argument("--disable--search-engine-choice-screen--")

service = Service("chromedriver-mac-arm64/chromedriver")

driver = webdriver.Chrome(service=service)
driver.get("http://demoqa.com/login")

input("Press enter to exit the browser")