# Explicit Wait: When we know that finding a specific web element is going to require explicit wait
# time (like 15 seconds which is greater than global wait time 5 seconds) like fetching 10,000 database
# records in table, then we use Explicit Wait.
# Explicit Wait overrides Implicit Wait for the applied specific element and waits for 15 seconds
# instead of 5 seconds.

import time
from selenium import webdriver
# chrome driver
from selenium.webdriver.chrome.service import Service

#-- Chrome
from selenium.webdriver.common.by import By
# Explicit Wait Imports
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from decimal import Decimal

service_object = Service("D:\\Python Workspace\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service_object)
driver.implicitly_wait(2)

driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")

driver.find_element(By.CSS_SELECTOR, ".search-keyword").send_keys("ber")
time.sleep(2)
results = driver.find_elements(By.XPATH, "//div[@class='products']/div")# It returns list[]

# i.e. list filled with web element objects or empty list. Empty list is also considered as valid.
# Means for empty list, it will not require to wait as empty list is also a list[] object.

# Implicit Wait only checks if element is returned by find_element/find_elements.
# It will not check if list is empty or not i.e. If list is empty because list is not loaded
# because of other types of waits. So Implicit Wait only waits for wait of find_element/find_elements call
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
wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, ".promoInfo")))
print(driver.find_element(By.CLASS_NAME, "promoInfo").text)

#Sum validation
prices = driver.find_elements(By.CSS_SELECTOR, "tr td:nth-child(5) p")
sum = 0
for price in prices:
    sum = sum + int(price.text)
print(sum)
totalAmount = int(driver.find_element(By.CSS_SELECTOR, ".totAmt").text)
assert sum == totalAmount

# 2 assignments given by Rahul Shetty in Udemy.
# 1. Discount validation.
exp_dis_perc_str = driver.find_element(By.CSS_SELECTOR, "div.products div span.discountPerc").text.rstrip("%")
exp_dis_perc = Decimal(exp_dis_perc_str)
exp_dis = (totalAmount * (exp_dis_perc/100))
exp_tot_aft_dis = totalAmount - exp_dis
print("Expected Total After Discount:", exp_tot_aft_dis)
act_tot_aft_dis = Decimal(driver.find_element(By.CSS_SELECTOR, "div.products div span.discountAmt").text)

assert totalAmount > act_tot_aft_dis

print("Actual Total After Discount:", act_tot_aft_dis)
is_match1 = exp_tot_aft_dis == act_tot_aft_dis
print(f"exp_tot_aft_dis == act_tot_aft_dis: {is_match1}")
assert is_match1

# 2nd one in the Assignment_Functional.py file. Actually both are repeated properly in
# Assignment_Functional.py file.

time.sleep(5)
