import requests
session = requests.Session()
session.cookies.set("sessionid", "abc")
res = session.get("https://example.com")
