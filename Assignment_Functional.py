# Assignment Functional: 2 Assignments given by Rahul Shetty in Udemy.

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

results2 = driver.find_elements(By.CSS_SELECTOR, "div.products div h4.product-name")
# ["Cucumber - 1 Kg", "Raspberry - 1/4 Kg", "Strawberry - 1/4 Kg"]
# It returns vegetables list[] that are searched with string "ber".

# 2 assignments given by Rahul Shetty in Udemy.
# 1. Compare actual list of vegetables with expected list of vegetables that are searched with string "ber".
exp_veg_list = ["Cucumber - 1 Kg", "Raspberry - 1/4 Kg", "Strawberry - 1/4 Kg"]
print("Expected Vegetables List:", exp_veg_list)
# It returns vegetables list[] that are searched with string "ber".
act_veg_list = []
for result2 in results2:
    # act_veg_list.append(result2.text.split("-")[0].strip())
    act_veg_list.append(result2.text)
print("Actual Vegetables List:", act_veg_list)
is_match1 = exp_veg_list == act_veg_list
print("exp_veg_list == act_veg_list:", is_match1)
assert is_match1

# 'result' tests continue.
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

# 2. Discount validation.
exp_dis_perc_str = driver.find_element(By.CSS_SELECTOR, "div.products div span.discountPerc").text.rstrip("%")
exp_dis_perc = Decimal(exp_dis_perc_str)
exp_dis = (totalAmount * (exp_dis_perc/100))
exp_tot_aft_dis = totalAmount - exp_dis
print("Expected Total After Discount:", exp_tot_aft_dis)
act_tot_aft_dis = Decimal(driver.find_element(By.CSS_SELECTOR, "div.products div span.discountAmt").text)

assert totalAmount > act_tot_aft_dis

print("Actual Total After Discount:", act_tot_aft_dis)
is_match2 = exp_tot_aft_dis == act_tot_aft_dis
print(f"exp_tot_aft_dis == act_tot_aft_dis: {is_match2}")
assert is_match2

time.sleep(5)
