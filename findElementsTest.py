import time
from selenium import webdriver
# chrome driver
from selenium.webdriver.chrome.service import Service

#-- Chrome
from selenium.webdriver.common.by import By

service_object = Service("D:\\Python Workspace\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service_object)

driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
driver.maximize_window()
time.sleep(2)
driver.find_element(By.ID, "autosuggest").send_keys("ind")
time.sleep(2)
countries = driver.find_elements(By.CSS_SELECTOR, "li[class='ui-menu-item'] a")
print("length of countries: ", len(countries))
for country in countries:
    if country.text == "India":
        country.click()
        break

# print(driver.find_element(By.ID, "autosuggest").text)
# print(driver.find_element(By.ID, "autosuggest").get_attribute("value"))
assert driver.find_element(By.ID, "autosuggest").get_attribute("value") == "India"

time.sleep(5)
