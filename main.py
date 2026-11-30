from selenium import webdriver

from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import os
import time

class WebAutomation:
    def __init__(self):

        chrome_options = Options()
        chrome_options.add_argument("--disable-search-engine-choice-screen")

        download_path = os.getcwd()
        prefs = {'download.default_directory': download_path}
       
        

        chrome_options.add_experimental_option('prefs',prefs)

        service = Service(os.path.join(os.path.dirname(__file__),"chromedriver-mac-arm64", "chromedriver")
)

        self.driver = webdriver.Chrome(options=chrome_options,service=service)

    def login(self,username, password):
        self.driver.get("http://demoqa.com/login")
        username_field = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located((By.ID, "userName")))
        password_field = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located((By.ID, "password")))

        login_button = self.driver.find_element(By.ID,"login")


        username_field.send_keys(username)
        password_field.send_keys(password)
        self.driver.execute_script("arguments[0].click();",login_button)

    def fill_form(self,fullname,email,current_address, permanenet_address):
        # WebDriverWait(self.driver, 10).until(EC.url_contains("profile"))
                                             
        # locate the elements dropdown and text box

        elements_dropdwn_field = self.driver.find_element(By.XPATH, '//*[@id="root"]/div/div/div/div[1]/div/div/div[1]/span/div')
        self.driver.execute_script("arguments[0].click();", elements_dropdwn_field)

        text_box_field = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located((By.ID, "item-0")))
        text_box_field.click()


    # locate the form fields

        fullname_field = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located((By.ID, "userName")))
        email_field = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located((By.ID, "userEmail")))
        current_add_field = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located((By.ID, "currentAddress")))
        permanent_add_field = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located((By.ID, "permanentAddress")))

    #submit the details

        fullname_field.send_keys(fullname)
        email_field.send_keys(email)
        current_add_field.send_keys(current_address)
        permanent_add_field.send_keys(permanenet_address)


        submit_button = self.driver.find_element(By.ID,"submit")
        self.driver.execute_script("arguments[0].click();",submit_button)
                                                    

                                            
                                             

    def download(self):

        upload_download = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//span[text()='Upload and Download']")))

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            upload_download
        )

        time.sleep(1)
        upload_download.click()
        download_button = self.driver.find_element(By.ID, "downloadButton")

        self.driver.execute_script("arguments[0].click();",download_button)

        time.sleep(5)

    def close(self):
        self.driver.quit()


if __name__ == "__main__":
    web_automation = WebAutomation()
    web_automation.login("studentuser","Student@321")
    web_automation.fill_form("Ice Cream","icecream@321.com" 
                             ,"Kwality wall's fridge","Ice-Cream land, Near Lotte Choco pie Street")
    
    web_automation.download()
    web_automation.close()




   






















