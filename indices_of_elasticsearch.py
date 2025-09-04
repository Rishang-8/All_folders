from elasticsearch import Elasticsearch
from elasticsearch.helpers import scan
import pandas as pd

from elasticsearch import Elasticsearch

# host = "http://13.232.255.127:9200"
host = "es.kubewaf.com"

# username = "rishang"
username = "Rishang"
# ELASTICSEARCH_PASSWORD=

password = "QRAUKmazzN8C631Mej9FYFpw49F"
# password = "DMrs@007"

es = Elasticsearch(
    [host],
    http_auth=(username, password),
)
print(es.ping())

indices = es.indices.get_alias().keys()

print("Indices in Elasticsearch:")
for index in indices:
    print(index)
