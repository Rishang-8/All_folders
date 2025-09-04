# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# import time

# # Setup Chrome driver
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# # Open Amazon homepage
# # driver.get("https://www.amazon.com/s?k=laptop&crid=3VRTQO91TAFMI&sprefix=laptop%2Caps%2C849&ref=nb_sb_noss_1")
# driver.get("https://www.youtube.com")

# search = driver.find_element(By.CLASS_NAME,"ytSearchboxComponentInput yt-searchbox-input title")

# search_box = driver.send("laptop")
# element = []

# # Wait for page to load
# time.sleep(30)

# product_title = driver.find_elements(By.CLASS_NAME, "a-size-medium a-spacing-none a-color-base a-text-normal")

# product_title = driver.find_elements(By.CLASS_NAME, "a-size-medium")
# search_box = driver.send("Laptop")

# for i in product_title:
#     print(i)


# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# import time
# import pandas as pd

# # Setup
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
# driver.get("https://www.amazon.com/s?k=laptop")
# time.sleep(3)

# product_title = []
# # Example 1: Using CLASS_NAME (only one class allowed)
# titles = driver.find_elements(By.CLASS_NAME, "a-size-medium")
# # o = driver.find_elements(By.CLASS_NAME,"a-size-medium a-s")
# for t in titles:
#     print("CLASS_NAME:", t.text)
#     product_title.append(t.text)

# # Example 2: Using CSS_SELECTOR (multiple classes)
# titles_css = driver.find_elements(By.CSS_SELECTOR, "span.a-size-medium.a-color-base.a-text-normal")

# for t in titles_css[:5]:
#     print("CSS_SELECTOR:", t.text)

# driver.quit()


# df = pd.DataFrame({
#     "Name" : product_title
# })

# print(df)

# Working fine #
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# import time
# import pandas as pd

# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# driver.get("https://www.amazon.com")
# time.sleep(3)

# item = "laptop"  
# search_box = driver.find_element(By.ID, "twotabsearchtextbox")
# search_box.send_keys(item)
# search_box.send_keys(Keys.RETURN)

# time.sleep(3)

# products = driver.find_elements(By.XPATH, "//div[@data-component-type='s-search-result']")

# product_titles = []

# items = []
# for product in products:
#     try:
#         title = product.find_element(By.CSS_SELECTOR, "a.a-link-normal.s-line-clamp-2.s-link-style.a-text-normal").text
#         product_titles.append(title)
#     except:
#         product_titles.append('NA')
#         title = "N/A"


# driver.quit()

# df = pd.DataFrame({
#     "title": product_titles
# })

# # df.to_csv('laptop.csv')

# print(df)

# Automate Another #
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import pandas as pd

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# # driver.get("https://www.amazon.com")
# driver.get("https://www.imdb.com/")
# driver.get("https://www.flipkart.com/")
# time.sleep(10)




# item = "Lay's"  
# search_box = driver.find_element(By.ID, "twotabsearchtextbox")
# search_box = driver.find_element(By.CLASS_NAME, "Pke_EE")

# search_box.send_keys(item)
# search_box.send_keys(Keys.RETURN)

# time.sleep(10)

# products = driver.find_elements(By.CLASS_NAME, "slAVV4")
# # ipc-metadata-list-summary-item__c
# products = driver.find_elements(By.XPATH, "(//a[@class='ipc-metadata-list-summary-item__t'][normalize-space()='Action'])[2]")


# product_titles = []

# items = []
# for product in products:
#     print("In loop")
#     try:
#         # title = product.find_element(By.CSS_SELECTOR, "a.a-link-normal.s-line-clamp-2.s-link-style.a-text-normal").text
#         title = product.find_element(By.CLASS_NAME, "a.ipc-metadata-list-summary-item__t").text
#         product_titles.append(title)
#     except:
#         product_titles.append('NA')
#         title = "N/A"


# # driver.quit()

# df = pd.DataFrame({
#     "title": product_titles
# })

# df.to_csv('laptop.csv')

# print(df)

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time

# # # 1️⃣ Set up driver (Chrome)
# # driver = webdriver.Chrome(executable_path='path_to_chromedriver')  # Replace with your path
# driver.maximize_window()



# # 2️⃣ Open IMDb Action Movies page
# driver.get("https://www.imdb.com/search/title/?genres=action&sort=year,desc")  # Action movies

# time.sleep(3)  # Wait for page to load

# # 3️⃣ Get movie titles
# # titles = driver.find_elements(By.XPATH, "(//a[@class='ipc-metadata-list-summary-item__t'][normalize-space()='Action'])[2]")
# titles = driver.find_elements(By.XPATH, "(//a[@class='ipc-metadata-list-summary-item__t'][normalize-space()='Action'])[2]")


# # 4️⃣ Print movie titles
# for idx, title in enumerate(titles, 1):
#     print(f"{idx}. {title.text}")

# # 5️⃣ Close driver
# driver.quit()



# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# import time

# # 1️⃣ Setup Chrome WebDriver
# # driver = webdriver.Chrome(executable_path="path_to_chromedriver")  # change path
# driver.maximize_window()

# # 2️⃣ Open Flipkart
# driver.get("https://www.flipkart.com")
# time.sleep(2)

# # 3️⃣ Close login popup
# try:
#     close_btn = driver.find_element(By.XPATH, "//button[contains(text(),'✕')]")
#     close_btn.click()
# except:
#     pass

# # 4️⃣ Search for "Lay's"
# search_box = driver.find_element(By.NAME, "q")
# search_box.send_keys("Lay's")
# search_box.send_keys(Keys.RETURN)
# time.sleep(3)

# # 5️⃣ Get product titles
# products = driver.find_elements(By.XPATH, "//a[@class='wjcEIp' or @class='s1Q9rs']")
# # print(products)
# # print("Lay's Products on Flipkart:")

# for i in products:
#     k = i.find_element(By.CSS_SELECTOR,"a.VJA3rP").text
#     print(k)
# # for idx, product in enumerate(products, 1):
# #     print(f"{idx}. {product.text}")

# # 6️⃣ Close browser
# # driver.quit()


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Setup Chrome driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.amazon.com")
time.sleep(3)

# Search for laptops
search_box = driver.find_element(By.ID, "twotabsearchtextbox")
search_box.send_keys("laptop")
search_box.send_keys(Keys.RETURN)
time.sleep(3)

laptop_data = []

while True:
    products = driver.find_elements(By.XPATH, "//div[@data-component-type='s-search-result']")
    for product in products:
        try:
            title = product.find_element(By.CSS_SELECTOR, "a.a-link-normal.s-line-clamp-2.s-link-style.a-text-normal").text        
        except:
            title = "N/A"
        try:
            price = product.find_element(By.CSS_SELECTOR, "span.a-price-whole").text
        
        except:
            price = "N/A"
        laptop_data.append({"title": title, "price": price})
    
    try:
        next_button = driver.find_element(By.XPATH, "//li[@class='a-last']/a")
        next_button.click()
        time.sleep(3)
    except:
        print("No more pages.")
        break

for idx, laptop in enumerate(laptop_data, 1):
    print(f"{idx}. {laptop['title']} - {laptop['price']}")

driver.quit()
