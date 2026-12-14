import time
from selenium import webdriver
# chrome driver
from selenium.webdriver.chrome.service import Service

#-- Chrome
from selenium.webdriver.common.by import By

name = "Rahul"
service_object = Service("D:\\Python Workspace\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service_object)

driver.get("https://rahulshettyacademy.com/AutomationPractice/")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR, "#name").send_keys(name)
driver.find_element(By.ID, "alertbtn").click()
time.sleep(2)
alert = driver.switch_to.alert
alertText = alert.text
print("Alert text: ", alertText)
assert name in alertText
alert.accept()
# alert.dismiss()

time.sleep(5)
