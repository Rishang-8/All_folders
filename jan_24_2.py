import pandas as pd
import numpy as np
from elasticsearch import Elasticsearch

# PREVIOUS #
# host = "http://13.232.255.127:9200"

# username = "rishang"
# password = "DMrs@007"

host = "http://kib.kubewaf.com:9200/"

username = "rishang"
password = "8Hk61>jj#8O5"

def create_connection(host,username,password):
    try:
        es = Elasticsearch([host],http_auth=(username, password),)
        print('Connection : ',es.ping())
        # fetch_data_from_elastic_search(index_name,query,size)
    except:
        print('Please check Credentials')


def fetch_data_from_elastic_search(index_name,query,size):
    
    # Initialize the scroll
    scroll = '1m'

    es = Elasticsearch([host],http_auth=(username, password),)
    result = es.search(index=index_name, body=query, scroll=scroll, size=size)  # Fetch 1000 documents per scroll
    result_scroll = result['_scroll_id']
    scroll_results = es.scroll(scroll_id=result_scroll, scroll='1m')
    
    block = []
    block_1 = []
    req = []
    timest = []
    method = []
    http_user_agent = []
    time_local = []
    up_stream_address = []
    http_referrer = []
    for i in result['hits']['hits']:
        document = i['_source']
        # print(i)
        try:
            block.append(i)
            block_1.append(i['_source'])
            req.append(i['_source']['request'])
            timest.append(i['_source']['@timestamp'])
            http_user_agent.append(i['_source']['http_user_agent'])
            method.append(i['_source']['method'])
            time_local.append(i['_source']['time_local'])
        except:
            print('NA')

    df = pd.DataFrame({
                        'request':req,
                        'timestamp':timest,
                        'Http User Agent':http_user_agent,
                        'Method':method,
                        'Time Local':time_local
    })
    df.to_csv('data_from_es.csv')
    print(df)

# Index Name #
index_name = 'filebeat-*'

# Query #
query = {"query": {"match_all": {}}}

# Size #
size = 9995

# Calling Function #
fetch_data_from_elastic_search(index_name,query,size)

