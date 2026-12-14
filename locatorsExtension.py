import time
from selenium import webdriver
# chrome driver
from selenium.webdriver.chrome.service import Service

#-- Chrome
from selenium.webdriver.common.by import By

service_object = Service("D:\\Python Workspace\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service_object)

driver.get("https://rahulshettyacademy.com/client")
driver.maximize_window()
time.sleep(2)
driver.find_element(By.LINK_TEXT, "Forgot password?").click()
time.sleep(2)
driver.find_element(By.XPATH, "//form/div[1]/input").send_keys("dipantanna15@gmail.com")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR, "form div:nth-child(2) input").send_keys("Hello@1234")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR, "#confirmPassword").send_keys("Hello@1234")
time.sleep(2)
# driver.find_element(By.XPATH, "//button[@type='submit']").click()
driver.find_element(By.XPATH, "//button[text()='Save New Password']").click()

time.sleep(5)

# Practice Projects:
# https://rahulshettyacademy.com/#/index
# https://rahulshettyacademy.com/practice
