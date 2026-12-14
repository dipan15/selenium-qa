import time
from selenium import webdriver
# chrome driver
from selenium.webdriver.chrome.service import Service

#-- Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

service_object = Service("D:\\Python Workspace\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service_object)

driver.get("https://rahulshettyacademy.com/angularpractice")
driver.maximize_window()

# ID, Xpath, CSSSelector, Classname, name, linkText
driver.find_element(By.NAME, "email").send_keys("john.doe@example.com")
driver.find_element(By.ID, "exampleInputPassword1").send_keys("123456")
driver.find_element(By.ID, "exampleCheck1").click()

# Xpath - //tagname[@attribute='value'] -> //input[@type='submit']
# CSSSelector - tagname[attribute='value'] -> input[type='submit'], #id, .classname
driver.find_element(By.CSS_SELECTOR, "input[name='name']").send_keys("Rahul")
driver.find_element(By.CSS_SELECTOR, "#inlineRadio1").click()

# Static Dropdown - Select class, Dynamic Dropdown - Xpath, CSSSelector
time.sleep(2)
dropdown = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
dropdown.select_by_visible_text("Female")
time.sleep(2)
dropdown.select_by_index(0)
time.sleep(2)
# dropdown.select_by_value("Female")

driver.find_element(By.XPATH, "//input[@type='submit']").click()
time.sleep(3)
driver.execute_script("window.scrollTo(0, 0);")
message = driver.find_element(By.CLASS_NAME, "alert-success").text
print(message)
assert "Success" in message
time.sleep(3)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(3)

driver.find_element(By.XPATH, "(//input[@type='text'])[3]").send_keys("helloagain")
time.sleep(3)
driver.find_element(By.XPATH, "(//input[@type='text'])[3]").clear()

time.sleep(3)
