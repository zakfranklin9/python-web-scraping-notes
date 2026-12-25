import time, requests
for i in range(5):
    r = requests.get("https://example.com")
    print(r.status_code)
    time.sleep(1)
