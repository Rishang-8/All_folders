from elasticsearch import Elasticsearch


# PREVIOUS #
# host = "http://13.232.255.127:9200"

# username = "rishang"
# password = "DMrs@007"

# Latest #
host = "http://kib.kubewaf.com:9200/"

username = "rishang"
password = "8Hk61>jj#8O5"

def create_connection(host,username,password):
    try:
        es = Elasticsearch([host],http_auth=(username, password),)
        print('Connection : ',es.ping())
    except:
        print('Please check Credentials')

create_connection(host,username,password)