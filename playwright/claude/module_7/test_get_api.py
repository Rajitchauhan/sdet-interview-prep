import requests

BASE = "https://restful-booker.herokuapp.com"
HEADERS = {"Accept": "application/json"}

BOOKING = {
    "firstname": "Test",
    "lastname": "User",
    "totalprice": 150,
    "depositpaid": True,
    "bookingdates": {"checkin": "2026-12-20", "checkout": "2026-12-25"},
    "additionalneeds": "Breakfast",
}


def get_token():
    r = requests.post(f"{BASE}/auth",
                      json={"username": "admin", "password": "password123"},
                      timeout=10)
    return r.json()["token"]


def test_create_and_read_booking():
    # --- Act 1: नई booking बनाओ ---
    created = requests.post(f"{BASE}/booking", json=BOOKING,
                            headers=HEADERS, timeout=10)
    assert created.status_code == 200
    booking_id = created.json()["bookingid"]

    # --- Act 2: उसे अलग से वापस पढ़ो ---
    fetched = requests.get(f"{BASE}/booking/{booking_id}",
                           headers=HEADERS, timeout=10)
    assert fetched.status_code == 200
    body = fetched.json()
    assert body["firstname"] == "Test"
    assert body["totalprice"] == 150
    assert body["bookingdates"]["checkin"] == "2026-12-20"

    # --- सफ़ाई: अपनी बनाई booking हटाओ ---
    token = get_token()
    deleted = requests.delete(f"{BASE}/booking/{booking_id}",
                              headers={"Cookie": f"token={token}"}, timeout=10)
    assert deleted.status_code == 201
    
    
def test_explore_negative_cases():
    # 1) जो booking है ही नहीं
    r = requests.get(f"{BASE}/booking/99999999", headers=HEADERS, timeout=10)
    print("missing id ->", r.status_code, r.text)

    # 2) बिना token के delete
    r = requests.delete(f"{BASE}/booking/1", timeout=10)
    print("no token ->", r.status_code, r.text)

    # 3) अधूरा data
    r = requests.post(f"{BASE}/booking", json={"firstname": "Only"},
                      headers=HEADERS, timeout=10)
    print("bad payload ->", r.status_code, r.text) 