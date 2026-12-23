import requests
for page in range(1, 4):
    r = requests.get(f"https://example.com/page/{page}")
    print(r.status_code)
