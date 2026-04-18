from selenium import webdriver
driver = webdriver.Chrome()
driver.get("https://www.bing.com")
print("successfully finished")
html=driver.page_source
print("The HTML code is:",html)
driver.quit()

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")

search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Selenium Python")
search_box.send_keys(Keys.RETURN)

time.sleep(3)

print("Test completed successfully")

driver.quit()
