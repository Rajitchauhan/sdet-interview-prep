#1 -  JSONPlaceholder /users par POST karo (name, email). Assert karo: 201,
# response mein tumhara name aur email hai, aur id aaya.
# Ek line mein likho: GET karne par kya milega aur kyun?
# 2 - restful-booker par unique naam ki booking banao.
# Assert karo: response ka Content-Type JSON hai,
# body["booking"] == payload, aur GET wali booking bhi == payload.
#3 -  Negative: totalprice ko "abc" (string) bhejo. 
# Pehle socho kya aana chahiye, phir chala kar dekho kya aaya. 
# Test "jo hona chahiye" ke hisaab se likho, 
# aur bug ho to xfail(strict=True) lagao.

import uuid
import requests

JSONPLACEHOLDER_URL = "https://jsonplaceholder.typicode.com"
BOOKER_URL = "https://restful-booker.herokuapp.com"
TIMEOUT = 10


# Q1: JSONPlaceholder POST /users
# Note: GET /users/{user_id} par 404 milega kyunki JSONPlaceholder mock API data save nahi karti.
def test_create_user_jsonplaceholder():
    payload = {"name": "RK", "email": "rajit@gmail.com"}
    post_res = requests.post(f"{JSONPLACEHOLDER_URL}/users", json=payload, timeout=TIMEOUT)

    assert post_res.status_code == 201, f"Expected 201, got {post_res.status_code}"

    data = post_res.json()
    assert data.get("name") == payload["name"], (
        f"Expected name={payload['name']!r}, got {data.get('name')!r}"
    )
    assert data.get("email") == payload["email"], (
        f"Expected email={payload['email']!r}, got {data.get('email')!r}"
    )

    user_id = data.get("id")
    assert user_id is not None, f"Expected id in response, got {data!r}"

    get_res = requests.get(f"{JSONPLACEHOLDER_URL}/users/{user_id}", timeout=TIMEOUT)
    assert get_res.status_code == 404, (
        f"Expected 404 from mock API for id={user_id}, got {get_res.status_code}"
    )


# Q2: Restful-Booker POST + Content-Type + GET persistence check
def test_create_and_verify_booking():
    payload = {
        "firstname": f"RK_{uuid.uuid4().hex[:6]}",
        "lastname": "Chauhan",
        "totalprice": 1500,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-12"},
        "additionalneeds": "Breakfast",
    }
    headers = {"Accept": "application/json"}

    resp = requests.post(
        f"{BOOKER_URL}/booking",
        json=payload,
        headers=headers,
        timeout=15,
    )
    assert resp.status_code == 200, f"Expected 200, got {resp.status_code}: {resp.text!r}"

    content_type = resp.headers.get("Content-Type", "")
    assert "application/json" in content_type.lower(), (
        f"Expected JSON Content-Type, got {content_type!r}"
    )

    body = resp.json()
    booking_id = body.get("bookingid")
    assert booking_id is not None, f"Missing bookingid in {body!r}"
    assert body.get("booking") == payload, (
        f"POST booking mismatch: expected {payload!r}, got {body.get('booking')!r}"
    )

    get_resp = requests.get(f"{BOOKER_URL}/booking/{booking_id}", headers=headers, timeout=15)
    assert get_resp.status_code == 200, f"Expected 200 on GET, got {get_resp.status_code}"
    assert get_resp.json() == payload, (
        f"GET booking mismatch: expected {payload!r}, got {get_resp.json()!r}"
    )