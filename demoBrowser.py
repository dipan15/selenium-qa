import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

# Chrome driver service. Selenium checks current Chrome version (160) and downloads the compatible (160) version Chrome driver automatically.

# Problem 1: Some companies has strict VPN policies and the automatic download of Chrome driver may not work.
#  In that case, you can manually download the compatible version of Chrome driver from https://chromedriver.chromium.org/downloads and
#  set the path to the driver in the code below.
# driver = webdriver.Chrome()

# Problem 2: If you are using old version Chrome like 55 which is not compatible with the latest Chrome driver (160),
#  then Selenium will not auto download the driver.
#  In that case, again you can download the compatible version of Chrome driver from https://chromedriver.chromium.org/downloads
#  and set the path to the driver in the code below.
service_object = Service("D:\\Python Workspace\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service_object)
driver.get("https://rahulshettyacademy.com")
driver.maximize_window()
print("Title of the website:", driver.title)
print("Current url:", driver.current_url)

time.sleep(5)
