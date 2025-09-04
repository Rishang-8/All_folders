# from elasticsearch import Elasticsearch

# host = "http://13.232.255.127:9200"

# username = "rishang"
# password = "DMrs@007"

# es = Elasticsearch(
#     [host],
#     http_auth=(username, password),
# )
# print(es.ping())



from elasticsearch import Elasticsearch

# host = "http://kib.kubewaf.com:5601/"
host = "http://kib.kubewaf.com:9200/"
# host = "https://es.kubewaf.com:443"

# username = "rishang"
username = "Rishang"
# password = "8Hk61>jj#8O5"
password = "QRAUKmazzN8C631Mej9FYFpw49F"
es = Elasticsearch(
    [host],
    http_auth=(username, password),
)
print(es.ping())

