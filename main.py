from selenium import webdriver

from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import os

chrome_options = Options()
chrome_options.add_argument("--disable-search-engine-choice-screen")

download_path = os.getcwd()
prefs = {'download.default_directory': download_path}

chrome_options.add_experimental_option('prefs',prefs)

service = Service("chromedriver-mac-arm64/chromedriver")

driver = webdriver.Chrome(options=chrome_options,service=service)
driver.get("http://demoqa.com/login")

# get username, password field
username_field = WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.ID, "userName")))
password_field = WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.ID, "password")))

login_button = driver.find_element(By.ID,"login")

# send the data

username_field.send_keys("studentuser")
password_field.send_keys("Student@321")
driver.execute_script("arguments[0].click();",login_button)

WebDriverWait(driver, 10).until(
    EC.url_contains("profile")
)



# locate the elements dropdown and text box

elements_dropdwn_field = driver.find_element(By.XPATH, '//*[@id="root"]/div/div/div/div[1]/div/div/div[1]/span/div')
driver.execute_script("arguments[0].click();", elements_dropdwn_field)

text_box_field = WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.ID, "item-0")))
text_box_field.click()


# locate the form fields

fullname_field = WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.ID, "userName")))
email_field = WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.ID, "userEmail")))
current_add_field = WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.ID, "currentAddress")))
permanent_add_field = WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.ID, "permanentAddress")))

#submit the details

fullname_field.send_keys("Ice Cream")
email_field.send_keys("icecream@321.com")
current_add_field.send_keys("Kwality wall's Fridge")
permanent_add_field.send_keys("Ice-cream Land, Near Lottie Choco Pie Street")


submit_button = driver.find_element(By.ID,"submit")
driver.execute_script("arguments[0].click();",submit_button)

# download and upload 
upload_download_field = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable(
        (By.XPATH, "//span[text()='Upload and Download']")
    )
)

driver.execute_script("arguments[0].scrollIntoView();", upload_download_field)
driver.execute_script("arguments[0].click();", upload_download_field)

WebDriverWait(driver, 10).until(
    EC.url_contains("upload-download")
)


print(driver.current_url)



download_button = driver.find_element(By.ID, "downloadButton")
driver.execute_script("arguments[0].click();", download_button)










input("Please press enter to exit the browser")
driver.quit()