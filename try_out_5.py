from device_detector import DeviceDetector
import pandas as pd
df = pd.read_csv(r'C:\Users\John\Downloads\dataset.csv')

is_bot = []
# device_name = []
os_name = []
os_version = []
engine = []
# device_brand_name = []
device_brand = []
device_model = []
device_type = []
for i in df['http_user_agent']:
# ua = 'Mozilla/5.0 (Linux; Android 4.3; C5502 Build/10.4.1.B.0.101) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/33.0.1750.136 Mobile Safari/537.36'
# Parse UA string and load data to dict of 'os', 'client', 'device' keys
    device = DeviceDetector(i).parse()
# Use helper methods to extract data by attribute
# device.is_bot()      # >>> False
    # print(device.is_bot())
    is_bot.append(device.is_bot())
    os_name.append(device.os_name())
    os_version.append(device.os_version())
    engine.append(device.engine())
    device_brand.append(device.device_brand())
    device_model.append(device.device_model())
    device_type.append(device.device_type())
df['Is Bot'] = is_bot
df['OS Name'] = os_name
df['OS Version'] = os_version
df['Engine'] = engine
df['Device Brand'] = device_brand
df['Device Model'] = device_model
df['Device Type'] = device_type
# df.to_csv('useragent_device_info.csv')
print(df)
# device.os_name()     # >>> Android
# device.os_version()  # >>> 4.3
# device.engine()      # >>> WebKit

# device.device_brand_name()  # >>> Sony
# device.device_brand()       # >>> SO
# device.device_model()       # >>> Xperia ZR
# device.device_type() 