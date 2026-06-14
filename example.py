from selenium import webdriver

from selenium.webdriver.chrome.service import Service

service = Service("chromedriver-mac-arm64/chromedriver")

driver = webdriver.Chrome(service=service)
driver.get("http://demoqa.com/login")

input("Press enter to exit the browser")