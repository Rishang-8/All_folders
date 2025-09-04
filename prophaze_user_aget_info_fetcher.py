from user_agents import parse
import pandas as pd
df = pd.read_csv(r'C:\Users\John\Downloads\dataset.csv')

num_1 = []
num_2 = []
num_3 = []
num_4 = []
num_5 = []
for i in df['http_user_agent']:
    user_agent = parse(i)
    # print(user_agent.browser)
    # num_1.append(user_agent.browser)
    # print(user_agent.browser.family)
    # num_2.append(user_agent.browser.family)
    # print(user_agent.browser.version)
    # num_3.append(user_agent.browser.version)
    # print(user_agent.browser.version_string)
    # num_4.append(user_agent.browser.version_string)
    # print(user_agent.device)
    num_5.append(user_agent.device)
# df['list_6'] = num_1
# df['list_7'] = num_2
# df['list_8'] = num_3
# df['list_9'] = num_4
df['list_10'] = num_5
# df.to_csv("dataset_final.csv")
df.to_csv('useragent_device_info.csv')
print(df)
# ran = []
# for i in df['http_referrer']:
#     user_agent = parse(i)
#     print(user_agent.browser)
#     ran.append(user_agent.browser)

# df = pd.DataFrame({'User Agent':ran})
# df.to_csv('ran.csv')