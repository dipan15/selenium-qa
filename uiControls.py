import time
from selenium import webdriver
# chrome driver
from selenium.webdriver.chrome.service import Service

#-- Chrome
from selenium.webdriver.common.by import By

service_object = Service("D:\\Python Workspace\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service_object)

driver.get("https://rahulshettyacademy.com/AutomationPractice/")
time.sleep(2)
checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox']")
print("length of checkboxes: ", len(checkboxes))
for checkbox in checkboxes:
    if checkbox.get_attribute("value") == "option2":
        checkbox.click()
        assert checkbox.is_selected()
        break
time.sleep(2)

radiobuttons = driver.find_elements(By.CSS_SELECTOR, ".radioButton")
print("length of radiobuttons: ", len(radiobuttons))
radiobuttons[2].click()
assert radiobuttons[2].is_selected()

time.sleep(3)

assert driver.find_element(By.ID, "displayed-text").is_displayed()
driver.find_element(By.ID, "hide-textbox").click()
assert not driver.find_element(By.ID, "displayed-text").is_displayed()

time.sleep(5)
