# import redis

# # Connect to the Redis server
# redis_host = '127.0.0.1'  # Replace with your Redis server host
# redis_port = 6379  # Replace with your Redis server port
# redis_db = 1  # Replace with your Redis database number

# # Create a Redis connection
# redis_client = redis.StrictRedis(host=redis_host, port=redis_port, db=redis_db)

# # Key to fetch
# key_to_fetch = 'my_key'

# # Fetch data from Redis
# data_from_redis = redis_client.get(key_to_fetch)

# if data_from_redis is not None:
#     # If data is found, decode it (assuming it's stored as bytes)
#     data_decoded = data_from_redis.decode('utf-8')
#     print(f"Data from Redis: {data_decoded}")
# else:
#     print(f"No data found for key: {key_to_fetch}")


# import redis

# # Connect to the Redis server
# redis_host = '127.0.0.1'
# redis_port = 6379
# redis_db = 0

# # Create a Redis connection
# redis_client = redis.StrictRedis(host=redis_host, port=redis_port, db=redis_db)

# # Get all keys
# all_keys = redis_client.keys('*')

# print("All Keys:")
# for key in all_keys:
#     print(key.decode('utf-8'))

# Create Database #

# import redis

# Connect to the Redis server and switch to database 1 #
# redis_host = '127.0.0.1'
# redis_port = 6379
# redis_db = 1

# redis_client = redis.StrictRedis(host=redis_host, port=redis_port, db=redis_db)


# Insert Data #
# import redis

# # Connect to the Redis server
# redis_host = '127.0.0.1'
# redis_port = 6379
# redis_db = 1

# # Create a Redis connection
# redis_client = redis.StrictRedis(host=redis_host, port=redis_port, db=redis_db)

# # Key and value to insert
# key_to_insert = 'my_key'
# value_to_insert = 'Hello, Redis! This is some data.'

# # Insert data into Redis
# redis_client.set(key_to_insert, value_to_insert)

# print(f"Data inserted: Key='{key_to_insert}', Value='{value_to_insert}'")

# Insert Table #

import redis
import json

# Connect to the Redis server
redis_client = redis.StrictRedis(host='localhost', port=6379, db=1)

# Example 1: Using Hashes
user1_data = {'username': 'john_doe', 'email': 'john@example.com'}
user2_data = {'username': 'jane_doe', 'email': 'jane@example.com'}

# Store data using hashes
redis_client.hset('user:1', mapping=user1_data)
redis_client.hset('user:2', mapping=user2_data)

# Retrieve data from hashes
user1_info = redis_client.hgetall('user:1')
user2_info = redis_client.hgetall('user:2')

print('User 1:', user1_info)
print('User 2:', user2_info)

# Example 2: Using JSON Serialization
user3_data = {'username': 'bob_smith', 'email': 'bob@example.com'}
user4_data = {'username': 'alice_jones', 'email': 'alice@example.com'}

# Serialize data to JSON and store as a string
redis_client.set('user:3', json.dumps(user3_data))
redis_client.set('user:4', json.dumps(user4_data))

# Retrieve and deserialize data from JSON
user3_info = json.loads(redis_client.get('user:3'))
user4_info = json.loads(redis_client.get('user:4'))

print('User 3:', user3_info)
print('User 4:', user4_info)



