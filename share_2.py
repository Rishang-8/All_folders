from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

driver.get("https://www.flipkart.com")
time.sleep(2)

try:
    driver.find_element(By.CLASS_NAME, "_2KpZ6l").click()  # Close 'X' button
except:
    pass

search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Lay's")
search_box.send_keys(Keys.RETURN)
time.sleep(3)

products = driver.find_elements(By.CLASS_NAME, "wjcEIp")  # Grid view titles

for idx, product in enumerate(products, 1):
    print(f"{idx}. {product.text}")

product_name = []
for i in products:
    print(i.text)
    product_name.append(i.text)

driver.quit()
