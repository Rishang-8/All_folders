import requests
import pandas as pd
def get_location(ip_address):
    url = f"https://ipinfo.io/{ip_address}/json"
    response = requests.get(url)
    data = response.json()
    return data

ip_address = "8.8.8.8"  # Replace with the IP address you want to look up
location = get_location(ip_address)

print("IP Address:", location["ip"])
print("Location:", location["city"], location["region"], location["country"])
print("Coordinates:", location["loc"])
print("Organization:", location["org"])

print(get_location('65.20.79.142'))

df = pd.read_csv(r'C:\Users\John\Downloads\dataset_2.csv')
print(df['remote_addr'])
ip_city = []
ip_country = []
# for i in df['remote_addr']:
#     print(get_location(i))
#     print("IP Address:", location["city"])
#     ip_city.append(location["ip"])
#     print(location["country"])
#     ip_country.append(location["country"])

# df_1 = pd.DataFrame({
#     "City":ip_city,
#     "Country":ip_country,
# })
# df.to_csv("location.csv")
# print(df_1)

from user_agents import parser

def check_user_agent(user_agent_string):
    parsed_agent = parser(user_agent_string)
    is_bot = parsed_agent['user_agent']['family'] == 'Spider'
    return is_bot

user_agent = "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"  # Replace with the user agent you want to check
is_bot = check_user_agent(user_agent)

if is_bot:
    print("Bot User Agent")
else:
    print("Genuine User Agent")
