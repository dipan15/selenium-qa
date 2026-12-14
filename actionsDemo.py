import time
from selenium import webdriver
# chrome driver
from selenium.webdriver.chrome.service import Service

#-- Chrome
from selenium.webdriver.common.by import By

from selenium.webdriver import ActionChains

service_object = Service("D:\\Python Workspace\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service_object)
driver.implicitly_wait(5)
driver.maximize_window()

driver.get("https://rahulshettyacademy.com/AutomationPractice/")
action = ActionChains(driver)
# action.double_click(driver.find_element(By.ID, "doubleClickBtn")).perform()

# context_click() method is used to right click on the element.
# action.context_click(driver.find_element(By.ID, "contextClickBtn")).perform()
# action.drag_and_drop(driver.find_element(By.ID, "dragbox"), driver.find_element(By.ID, "dropbox")).perform()

# By .perform() method only, action gets activated.
action.move_to_element(driver.find_element(By.ID, "mousehover")).perform()
action.context_click(driver.find_element(By.LINK_TEXT, "Top")).perform()

time.sleep(2)
driver.find_element(By.CSS_SELECTOR, "").send_keys()


time.sleep(5)
