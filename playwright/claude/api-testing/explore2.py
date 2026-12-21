import uuid
import requests

BASE_URL = "https://restful-booker.herokuapp.com"
TIMEOUT = 15
JSON = {"Accept": "application/json"}

unique = uuid.uuid4().hex[:6]            # jaise 'a3f9c1'
payload = {
    "firstname": f"RK_{unique}",
    "lastname": "Chauhan",
    "totalprice": 1500,
    "depositpaid": True,
    "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-12"},
    "additionalneeds": "Breakfast",
}
resp = requests.post(f"{BASE_URL}/booking", json=payload, headers=JSON, timeout=TIMEOUT)
print(resp.status_code)      # docs: 200 (convention kehta hai 201, ye ek aur bug hai)
body = resp.json()
print(body)                  # {"bookingid": 1234, "booking": {...wahi payload...}}
booking_id = body["bookingid"]