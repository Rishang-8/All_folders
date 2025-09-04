# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# import time


# service = Service(excutable_path = 'chromedriver.exe')
# driver = webdriver.Chrome(service = service)

# driver.get('www.google.com')

# time.sleep(10)

# # driver.quit()


# Working #
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager

# # Setup Chrome driver
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# # Open Google
# # driver.get("https://www.google.com")
# driver.get("https://www.amazon.com/")

# # Keep the browser open for a while (optional)
# input("youtube")

# # Close browser
# driver.quit()

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Setup Chrome driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open Amazon homepage
driver.get("https://www.amazon.com")

# Wait for page to load
time.sleep(3)

# Find search box and enter "laptop"
search_box = driver.find_element(By.ID, "twotabsearchtextbox")
# search_box = driver.find_element(By.CLASS_NAME,"nav-input nav-progressive-attribute")
search_box.send_keys("laptop")
search_box.send_keys(Keys.ENTER)

# Let search results load
time.sleep(3)

# Collect product data
# products = driver.find_elements(By.XPATH, "//div[@data-component-type='s-search-result']")
products = driver.find_elements(By.CLASS_NAME,"a-section a-spacing-small a-spacing-top-small")

laptop_data = []
for product in products[:15]:  # limit to first 15 results
    try:
        # title = product.find_element(By.XPATH, ".//span[@class='a-size-medium a-color-base a-text-normal']").text
        title = product.find_element(By.CLASS_NAME, "a-size-medium a-spacing-none a-color-base a-text-normal").text
    except:
        title = "N/A"

    try:
        price_whole = product.find_element(By.XPATH, ".//span[@class='a-price-whole']").text
        price_fraction = product.find_element(By.XPATH, ".//span[@class='a-price-fraction']").text
        price = f"${price_whole}{price_fraction}"
    except:
        price = "N/A"

    laptop_data.append({"title": title, "price": price})

# Print results
for idx, laptop in enumerate(laptop_data, 1):
    print(f"{idx}. {laptop['title']} - {laptop['price']}")

# Close browser
# driver.quit()
