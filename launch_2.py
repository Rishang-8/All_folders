# import requests

# # List of URLs to request
# urls = [
#     "GET / HTTP/1.1",
#     "GET /cve/nsk-user-agent-string-switcher-service-0-3-5-user-agent-cross-site-scripting/ HTTP/1.1",
#     "POST /wp-cron.php?doing_wp_cron=1692124174.1254529953002929687500 HTTP/1.1",
#     "GET /wp-content/uploads/2021/03/prophaze-logo-2.png HTTP/1.1",
#     "POST /wp-login.php HTTP/1.1",
#     "GET /wp-content/plugins/elementor-pro/assets/lib/smartmenus/jquery.smartmenus.min.js HTTP/1.1",
#     "GET /cve/totop-link-plugin-up-to-1-7-1-on-wordpress-base64-user-input-unserialize-deserialization/ HTTP/1.1",
#     "GET /cve/flightlog-plugin-up-to-3-0-2-on-wordpress-post-sql-injection/ HTTP/1.1",
#     "POST /xmlrpc.php HTTP/1.1",
#     "GET /cve/per-page-add-to-head-plugin-up-to-1-4-3-on-wordpress-settings-cross-site-request-forgery/ HTTP/1.1",
#     "GET /http-protocol-violation/ HTTP/1.1",
#     "GET /cve/microsoft-windows-storage-spaces-controller-privilege-escalation/ HTTP/1.1",
#     "GET /cve/rockwell-automation-rslinx-classic-versions-4-1-00-and-prior-an-authenticated-local-attacker-could-modify-a-registry-key/ HTTP/1.1"

#     # Add more URLs as needed
# ]

# # Sending GET requests to the specified URLs
# for url in urls:
#     response = requests.get(url)
#     print()


# Break #

class people:
    def __init__(self,name,age,mark):
        self.name = name
        self.age = age
        self.mark = mark

p1 = people('Rishang',30,80)
# print(p1.name)
# print(p1.age)
# print(p1.mark)


str = 'ABC'
# print(str.lower())

x = 'Turning Python Dev'
# print(x.split())

list = [1,2,3,4,5,6,7]
print(list)
list.reverse()
print(list)

a = lambda x,y : x+y
print(a(4,5))