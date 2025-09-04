from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import pandas as pd

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://www.amazon.com")
time.sleep(3)

item = "laptop"  
search_box = driver.find_element(By.ID, "twotabsearchtextbox")
search_box.send_keys(item)
search_box.send_keys(Keys.RETURN)

time.sleep(3)

products = driver.find_elements(By.XPATH, "//div[@data-component-type='s-search-result']")

product_titles = []
product_price = []

items = []
for product in products:
    # print(product)
    try:
        title = product.find_element(By.CSS_SELECTOR, "a.a-link-normal.s-line-clamp-2.s-link-style.a-text-normal").text
        product_titles.append(title)
    except:
        product_titles.append('NA')
        title = "N/A"

    try:
        price = product.find_element(By.CSS_SELECTOR, "span.a-price-whole").text
        product_price.append(price)
    except:
        product_price.append('NA')
        title = "N/A"


driver.quit()

df = pd.DataFrame({
    "title": product_titles,
    "Price":product_price
})

# df.to_csv('laptop.csv')

print(df)