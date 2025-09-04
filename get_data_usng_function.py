from elasticsearch import Elasticsearch
from elasticsearch.helpers import scan
import pandas as pd

from elasticsearch import Elasticsearch

host = "http://13.232.255.127:9200"

username = "rishang"
password = "DMrs@007"

es = Elasticsearch(
    [host],
    http_auth=(username, password),
)

# resp = es.get(index="filebeat-*", id=2)
# print(resp['_source'])

# resp = es.index(index="filebeat-*", id=1, document='')  
# print(resp['result'])

# Working
# res = es.search(index='filebeat-*',body = {"from":0,"size":5,"query":{"match":{"Document":"timestamp"}}})
# print(res)

index_name = "filebeat-*"

# Define your query to retrieve all documents (match all)
query = {"query": {"match_all": {}}}

# Initialize the scroll
scroll = '5h'  # Specify the time window for how long the scroll will be kept alive

# Start the initial search with scroll
result = es.search(index=index_name, body=query, scroll=scroll, size=5)  # Fetch 1000 documents per scroll
# req = []
# timest = []
method = []
# http_user_agent = []
# time_local = []
# up_stream_address = []
# http_referrer = []
# for i in result['hits']['hits']:
    # print(i['_source']['method'])
#     req.append(i['_source']['request'])
    # method.append(i['_source']['method'])
#     timest.append(i['_source']['@timestamp'])
#     http_user_agent.append(i['_source']['http_user_agent'])
#     time_local.append(i['_source']['time_local'])
#     up_stream_address.append(i['_source']['upstream_addr'])
#     http_referrer.append(i['_source']['http_referrer'])

req = []

# Process the retrieved data
while len(result['hits']['hits']) > 0:
    for hit in result['hits']['hits']:
        print(hit['_source'])  # This will print the source of each document
        try:
            # print(result['_source']['request'])
            req.append(result['_source']['request'])
        except:
            # print('NA')
            req.append('NA')

    # Perform a scroll request to get the next set of results
    scroll_id = result['_scroll_id']
    print('scroll id',scroll_id)
    result = es.scroll(scroll_id=scroll_id, scroll=scroll)
    print('result : ',result)

# Checking
# for i in result['hits']['hits']:
    # print(i)
    # scroll_id = i['_scroll_id']
    # print(scroll_id)



df = pd.DataFrame({
                    'Request':req,
                #    'Timestamp':timest,
                #    'Method':method,
                #    'http_user_agent':http_user_agent,
                #    'Local Time':time_local,
                #    'Upstream Address':up_stream_address,
                #    'http Referrer':http_referrer
                   })
# df.to_csv('es_data.csv')
print(df)