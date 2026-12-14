# Implicit wait: When we want to apply global wait time which is maximum time applied for all web
# elements i.e. applied for each and every line of code, then we use Implicit wait.

import time
from selenium import webdriver
# chrome driver
from selenium.webdriver.chrome.service import Service

#-- Chrome
from selenium.webdriver.common.by import By

service_object = Service("D:\\Python Workspace\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service_object)
driver.implicitly_wait(5)
# We declared Implicit Wait for seconds.
# So, 5 seconds is a global time out for all elements.
# It will wait for maximum 5 seconds if any element is not visible or available.
# It may need to wait for only 2 seconds or 1 second.
# It may wait for only 2 seconds if element appears available or is visible
# after 2 seconds.
# Then in this case, 3 seconds are saved.
# Declare Implicit Wait after creating Chrome driver object.

driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")

driver.find_element(By.CSS_SELECTOR, ".search-keyword").send_keys("ber")
time.sleep(2)
results = driver.find_elements(By.XPATH, "//div[@class='products']/div")# It returns list[]
# i.e. list filled with web element objects or empty list. Empty list is also considered as valid.
# Means for empty list, it will not require to wait as empty list is also a list[] object.
# Implicit Wait only checks if element is returned by find_element/find_elements.
# It will not check if list is empty or not i.e. If list is empty because list is not loaded
# because of other types of waits. So Implicit Wait only waits for wait of find_element/find_elements
# and not for other types of waits.
# So we require time.sleep(2) here in line #24 before driver.find_elements() in line #25.

count = len(results)
assert count > 0
for result in results:
    result.find_element(By.XPATH, "div/button").click()
driver.find_element(By.CSS_SELECTOR, "img[alt='Cart']").click()
driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()
driver.find_element(By.CSS_SELECTOR, ".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR, ".promoBtn").click()

print(driver.find_element(By.CLASS_NAME, "promoInfo").text)

time.sleep(5)
