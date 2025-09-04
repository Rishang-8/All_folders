# from elasticsearch import Elasticsearch
# from elasticsearch.helpers import scan
# import pandas as pd
# from device_detector import DeviceDetector
# from elasticsearch import Elasticsearch

# # host = "http://13.232.255.127:9200"
# # host = "http://148.113.8.212:9200"
# # host = "https://enigma.kubewaf.com:5601/" # update on 08/4/24
# # host = "https://es.kubewaf.com:443"
# host = "http://13.232.255.127:9200"

# # username = "rishang"
# username = "Rishang"        # Update on 08/4/24
# # password = "DMrs@007"
# # password = "P0JATLGLNcsqH2YuK4N"  # 20-03-2024 
# password = "QRAUKmazzN8C631Mej9FYFpw49F"
# # password = "8Hk61>jj#8O5"
# es = Elasticsearch(
#     [host],
#     http_auth=(username, password),
# )

# resp = es.get(index="filebeat-*", id=2)
# print(resp['_source'])

# # # resp = es.index(index="filebeat-*", id=1, document='')  
# # # print(resp['result'])

# # # Working
# # # res = es.search(index='filebeat-*',body = {"from":0,"size":5,"query":{"match":{"Document":"timestamp"}}})
# # # print(res)

# # index_name = "filebeat-*"

# # # Define your query to retrieve all documents (match all)
# # query = {"query": {"match_all": {}}}

# # # Initialize the scroll
# # scroll = '5h'  # Specify the time window for how long the scroll will be kept alive

# # # Start the initial search with scroll
# # result = es.search(index=index_name, body=query, scroll=scroll, size=9999)  # Fetch 1000 documents per scroll
# # print(result)
# # req = []
# # timest = []
# # method = []
# # http_user_agent = []
# # time_local = []
# # up_stream_address = []
# # http_referrer = []
# # for i in result['hits']['hits']:
# #     # promt
# #     try:
# #         req.append(i['_source']['request'])
# #     except:
# #         req.append('NA')

# #     try:
# #         method.append(i['_source']['method'])
# #     except:
# #         method.append('NA')
    
# #     try:
# #         timest.append(i['_source']['@timestamp'])
# #     except:
# #         timest.append('NA')
    
# #     try:
# #         http_user_agent.append(i['_source']['http_user_agent'])
# #     except:
# #         http_user_agent.append('NA')
    
# #     try:
# #         time_local.append(i['_source']['time_local'])
# #     except:
# #         time_local.append('NA')
    
# #     try:
# #         up_stream_address.append(i['_source']['upstream_addr'])
# #     except:
# #         up_stream_address.append('NA')
    
# #     try:
# #         http_referrer.append(i['_source']['http_referrer'])
# #     except:
# #         http_referrer.append('NA')
# # # Process the retrieved data
# # # while len(result['hits']['hits']) > 0:
# # #     for hit in result['hits']['hits']:
# # #         # print(hit['_source'])  # This will print the source of each document
# # #         try:
# # #             print(hit['_source']['request'])
# # #             req.append(hit['_source']['request'])
# # #         except:
# # #             # print('NA')
# # #             req.append('NA')

# # #     # Perform a scroll request to get the next set of results
# # #     # scroll_id = result['_scroll_id']
# # #     # result = es.scroll(scroll_id=scroll_id, scroll=scroll)


# # df = pd.DataFrame({'Request':req,
# #                    'Timestamp':timest,
# #                    'Method':method,
# #                    'http_user_agent':http_user_agent,
# #                    'Local Time':time_local,
# #                    'Upstream Address':up_stream_address,
# #                    'http Referrer':http_referrer
# #                    })
# # # df.to_csv('es_data.csv')
# # print(df)

# # is_bot = []
# # # device_name = []
# # os_name = []
# # os_version = []
# # engine = []
# # # device_brand_name = []
# # device_brand = []
# # device_model = []
# # device_type = []

# # for i in df['http_user_agent']:
# #     try:
# #         device = DeviceDetector(i).parse()
# #     except:
# #         print('NA')
# #     is_bot.append(device.is_bot())
# #     os_name.append(device.os_name())
# #     os_version.append(device.os_version())
# #     engine.append(device.engine())
# #     device_brand.append(device.device_brand())
# #     device_model.append(device.device_model())
# #     device_type.append(device.device_type())

# # df['Is Bot'] = is_bot
# # df['OS Name'] = os_name
# # df['OS Version'] = os_version
# # df['Engine'] = engine
# # df['Device Brand'] = device_brand
# # df['Device Model'] = device_model
# # df['Device Type'] = device_type
# # df.to_csv('data_20_03_2024.csv')
# # print(df)



# # import pandas as pd
# # df = pd.read_csv(r'data_20_03_2024.csv')
# # print(df)
# # # print(df['Request'])
# # version = []
# # for i in df['Request']:
# #     try:
# #         # print(i.split('/'))
# #         version.append(i.split('/')[-1])
# #     except:
# #         version.append('NA')
# #         # print('NA')
# # df['Version'] = version
# # print(df)

import requests
import json

cookies = {
    'zl': 'en',
    'fbtrack': '26bbabf0c52e5622720f0f49ac383a79',
    'fre': '0',
    'rd': '1380000',
    '_gcl_au': '1.1.1193915232.1739900653',
    '_fbp': 'fb.1.1739900653586.65012211489396749',
    '_ga_3NH52KS4KE': 'GS1.2.1739900653.1.1.1739900694.19.0.0',
    'PHPSESSID': '283bcf4295551d441ca544a33111ce12',
    'csrf': '12d48b4faa97541f19ea23ff2fcb0ef2',
    'fbcity': '34',
    'ltv': '34',
    'lty': '34',
    'locus': '%7B%22addressId%22%3A0%2C%22lat%22%3A27.18%2C%22lng%22%3A78.02%2C%22cityId%22%3A34%2C%22ltv%22%3A34%2C%22lty%22%3A%22city%22%2C%22fetchFromGoogle%22%3Afalse%2C%22dszId%22%3A14225%2C%22fen%22%3A%22Agra%22%7D',
    'ak_bmsc': '1A9B2120F0B0698B9332A2D0FC744FDD~000000000000000000000000000000~YAAQzwFAF76O2LiVAQAAoKd30Rui8DTThd2o+1w5hkIYfmrO8xMODoQwabJXxHaJwMulnC+8zKDsJUwBzGlNyaTqs3onGggmVVledusCCzL8NlLdDxAzHFjRckQZ6mQhi6nDsNgsXbpCtvF8jyLEwoc0XCqnTLI0JVfNXCiZZxmy5sE8+i0gTMCY2mh2auj0VXMU0f88nMFHFD5RVseWrLAcis/3niwLsH04wCC06G01UIARGnx94nyWSozzBzVgC820zEZepW09YixxX2Smu8D829V3EuvYyBepK3frDkWEM6EYic3G1jE9GD278j0T+FC+gJ7dsZs4RZj8oEbp3x57DIFmr5+oUOEVxqGB6P4yecLa9AWFEFAuj4ADqfpazeNaBgQBd1f8RNTkjY7gx8xNtysWaf8skyi/111JSnH+',
    '_gid': 'GA1.2.1805248931.1742976034',
    '_gat_global': '1',
    '_gat_city': '1',
    '_gat_country': '1',
    '_ga': 'GA1.1.1671038198.1739900653',
    '_ga_2XVFHLPTVP': 'GS1.1.1742976035.3.1.1742976045.50.0.0',
    '_ga_G0JP133EYW': 'GS1.2.1742976035.1.1.1742976046.0.0.0',
    '_ga_X6B66E85ZJ': 'GS1.2.1742976036.2.1.1742976046.50.0.0',
    'AWSALBTG': 'E5D1Skv7vsIrzXa/GVRaJOnVAhzbem88dt/PDdBJ2UHWpy1gL8s31rs+yf8Mu5KwGQo5t6doVUjd97f8rXUCEW91MkbTSUnRZz4rFNtQgCteB5CqNxZasl1MJ1aKKPoQNk4Xf083kPIeYiSf4xOsJQ2miJun3zbdl0y6OL0+1auu',
    'AWSALBTGCORS': 'E5D1Skv7vsIrzXa/GVRaJOnVAhzbem88dt/PDdBJ2UHWpy1gL8s31rs+yf8Mu5KwGQo5t6doVUjd97f8rXUCEW91MkbTSUnRZz4rFNtQgCteB5CqNxZasl1MJ1aKKPoQNk4Xf083kPIeYiSf4xOsJQ2miJun3zbdl0y6OL0+1auu',
    '_dd_s': 'rum=0&expire=1742976952003',
}

headers = {
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.9',
    'content-type': 'application/json',
    'origin': 'https://www.zomato.com',
    'priority': 'u=1, i',
    'referer': 'https://www.zomato.com/agra/restaurants',
    'sec-ch-ua': '"Chromium";v="134", "Not:A-Brand";v="24", "Microsoft Edge";v="134"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36 Edg/134.0.0.0',
    'x-zomato-csrft': '12d48b4faa97541f19ea23ff2fcb0ef2',
    # 'cookie': 'zl=en; fbtrack=26bbabf0c52e5622720f0f49ac383a79; fre=0; rd=1380000; _gcl_au=1.1.1193915232.1739900653; _fbp=fb.1.1739900653586.65012211489396749; _ga_3NH52KS4KE=GS1.2.1739900653.1.1.1739900694.19.0.0; PHPSESSID=283bcf4295551d441ca544a33111ce12; csrf=12d48b4faa97541f19ea23ff2fcb0ef2; fbcity=34; ltv=34; lty=34; locus=%7B%22addressId%22%3A0%2C%22lat%22%3A27.18%2C%22lng%22%3A78.02%2C%22cityId%22%3A34%2C%22ltv%22%3A34%2C%22lty%22%3A%22city%22%2C%22fetchFromGoogle%22%3Afalse%2C%22dszId%22%3A14225%2C%22fen%22%3A%22Agra%22%7D; ak_bmsc=1A9B2120F0B0698B9332A2D0FC744FDD~000000000000000000000000000000~YAAQzwFAF76O2LiVAQAAoKd30Rui8DTThd2o+1w5hkIYfmrO8xMODoQwabJXxHaJwMulnC+8zKDsJUwBzGlNyaTqs3onGggmVVledusCCzL8NlLdDxAzHFjRckQZ6mQhi6nDsNgsXbpCtvF8jyLEwoc0XCqnTLI0JVfNXCiZZxmy5sE8+i0gTMCY2mh2auj0VXMU0f88nMFHFD5RVseWrLAcis/3niwLsH04wCC06G01UIARGnx94nyWSozzBzVgC820zEZepW09YixxX2Smu8D829V3EuvYyBepK3frDkWEM6EYic3G1jE9GD278j0T+FC+gJ7dsZs4RZj8oEbp3x57DIFmr5+oUOEVxqGB6P4yecLa9AWFEFAuj4ADqfpazeNaBgQBd1f8RNTkjY7gx8xNtysWaf8skyi/111JSnH+; _gid=GA1.2.1805248931.1742976034; _gat_global=1; _gat_city=1; _gat_country=1; _ga=GA1.1.1671038198.1739900653; _ga_2XVFHLPTVP=GS1.1.1742976035.3.1.1742976045.50.0.0; _ga_G0JP133EYW=GS1.2.1742976035.1.1.1742976046.0.0.0; _ga_X6B66E85ZJ=GS1.2.1742976036.2.1.1742976046.50.0.0; AWSALBTG=E5D1Skv7vsIrzXa/GVRaJOnVAhzbem88dt/PDdBJ2UHWpy1gL8s31rs+yf8Mu5KwGQo5t6doVUjd97f8rXUCEW91MkbTSUnRZz4rFNtQgCteB5CqNxZasl1MJ1aKKPoQNk4Xf083kPIeYiSf4xOsJQ2miJun3zbdl0y6OL0+1auu; AWSALBTGCORS=E5D1Skv7vsIrzXa/GVRaJOnVAhzbem88dt/PDdBJ2UHWpy1gL8s31rs+yf8Mu5KwGQo5t6doVUjd97f8rXUCEW91MkbTSUnRZz4rFNtQgCteB5CqNxZasl1MJ1aKKPoQNk4Xf083kPIeYiSf4xOsJQ2miJun3zbdl0y6OL0+1auu; _dd_s=rum=0&expire=1742976952003',
}

json_data = {
    'context': 'dineout',
    'filters': '{"searchMetadata":{"previousSearchParams":"{\\"PreviousSearchId\\":\\"91391ad8-3761-4e9a-9ca7-6652f571be00\\",\\"PreviousSearchFilter\\":[\\"{\\\\\\"category_context\\\\\\":\\\\\\"go_out_home\\\\\\"}\\",\\"\\",\\"{\\\\\\"context\\\\\\":\\\\\\"dineout_home\\\\\\"}\\"]}","postbackParams":"{\\"total_restaurants_shown\\":81,\\"total_results_shown\\":81,\\"page\\":7,\\"solr_offset\\":81,\\"search_id\\":\\"91391ad8-3761-4e9a-9ca7-6652f571be00\\"}","totalResults":1977,"hasMore":true,"getInactive":false},"dineoutAdsMetaData":{},"appliedFilter":[{"filterType":"category_sheet","filterValue":"go_out_home","isHidden":true,"isApplied":true,"postKey":"{\\"category_context\\":\\"go_out_home\\"}"},{"filterType":"context","filterValue":"dineout_home","isHidden":true,"isApplied":true,"postKey":"{\\"context\\":\\"dineout_home\\"}"}],"urlParamsForAds":{}}',
    'addressId': 0,
    'entityId': 34,
    'entityType': 'city',
    'locationType': '',
    'isOrderLocation': 1,
    'cityId': 34,
    'latitude': '27.1800000000000000',
    'longitude': '78.0200000000000000',
    'userDefinedLatitude': 27.18,
    'userDefinedLongitude': 78.02,
    'entityName': 'Agra',
    'orderLocationName': 'Agra',
    'cityName': 'Agra',
    'countryId': 1,
    'countryName': 'India',
    'displayTitle': 'Agra',
    'o2Serviceable': True,
    'placeId': '14225',
    'cellId': '4140058016516931584',
    'deliverySubzoneId': 14225,
    'placeType': 'DSZ',
    'placeName': 'Agra',
    'isO2City': True,
    'fetchFromGoogle': False,
    'fetchedFromCookie': True,
    'isO2OnlyCity': False,
    'address_template': [],
    'otherRestaurantsUrl': '',
}

response = requests.post('https://www.zomato.com/webroutes/search/home', cookies=cookies, headers=headers, json=json_data)
# print(response)
data = json.loads(response.text)
for i in data:
    print(i)
# Note: json_data will not be serialized by requests
# exactly as it was in the original request.
#data = '{"context":"dineout","filters":"{\\"searchMetadata\\":{\\"previousSearchParams\\":\\"{\\\\\\"PreviousSearchId\\\\\\":\\\\\\"91391ad8-3761-4e9a-9ca7-6652f571be00\\\\\\",\\\\\\"PreviousSearchFilter\\\\\\":[\\\\\\"{\\\\\\\\\\\\\\"category_context\\\\\\\\\\\\\\":\\\\\\\\\\\\\\"go_out_home\\\\\\\\\\\\\\"}\\\\\\",\\\\\\"\\\\\\",\\\\\\"{\\\\\\\\\\\\\\"context\\\\\\\\\\\\\\":\\\\\\\\\\\\\\"dineout_home\\\\\\\\\\\\\\"}\\\\\\"]}\\",\\"postbackParams\\":\\"{\\\\\\"total_restaurants_shown\\\\\\":81,\\\\\\"total_results_shown\\\\\\":81,\\\\\\"page\\\\\\":7,\\\\\\"solr_offset\\\\\\":81,\\\\\\"search_id\\\\\\":\\\\\\"91391ad8-3761-4e9a-9ca7-6652f571be00\\\\\\"}\\",\\"totalResults\\":1977,\\"hasMore\\":true,\\"getInactive\\":false},\\"dineoutAdsMetaData\\":{},\\"appliedFilter\\":[{\\"filterType\\":\\"category_sheet\\",\\"filterValue\\":\\"go_out_home\\",\\"isHidden\\":true,\\"isApplied\\":true,\\"postKey\\":\\"{\\\\\\"category_context\\\\\\":\\\\\\"go_out_home\\\\\\"}\\"},{\\"filterType\\":\\"context\\",\\"filterValue\\":\\"dineout_home\\",\\"isHidden\\":true,\\"isApplied\\":true,\\"postKey\\":\\"{\\\\\\"context\\\\\\":\\\\\\"dineout_home\\\\\\"}\\"}],\\"urlParamsForAds\\":{}}","addressId":0,"entityId":34,"entityType":"city","locationType":"","isOrderLocation":1,"cityId":34,"latitude":"27.1800000000000000","longitude":"78.0200000000000000","userDefinedLatitude":27.18,"userDefinedLongitude":78.02,"entityName":"Agra","orderLocationName":"Agra","cityName":"Agra","countryId":1,"countryName":"India","displayTitle":"Agra","o2Serviceable":true,"placeId":"14225","cellId":"4140058016516931584","deliverySubzoneId":14225,"placeType":"DSZ","placeName":"Agra","isO2City":true,"fetchFromGoogle":false,"fetchedFromCookie":true,"isO2OnlyCity":false,"address_template":[],"otherRestaurantsUrl":""}'
#response = requests.post('https://www.zomato.com/webroutes/search/home', cookies=cookies, headers=headers, data=data)