import requests

BASE_URL = "https://restful-booker.herokuapp.com"

resp = requests.get(f"{BASE_URL}/ping", timeout=15)
print(resp.status_code)          # docs ke hisaab se: 201