#3 -  Negative: totalprice ko "abc" (string) bhejo. 
# Pehle socho kya aana chahiye, phir chala kar dekho kya aaya. 
# Test "jo hona chahiye" ke hisaab se likho, 
# aur bug ho to xfail(strict=True) lagao.


from datetime import date, timedelta
import uuid

import pytest
import requests

BOOKER_URL = "https://restful-booker.herokuapp.com"
TIMEOUT = 15


@pytest.mark.xfail(
    strict=True,
    raises=AssertionError,
    reason="BUG: Restful-Booker accepts totalprice='abc' with 200 and stores null instead of 400/422",
)
def test_create_booking_rejects_non_numeric_totalprice():
    checkin = date.today() + timedelta(days=2)
    checkout = date.today() + timedelta(days=5)

    payload = {
        "firstname": f"RK_{uuid.uuid4().hex[:6]}",
        "lastname": "Chauhan",
        "totalprice": "abc",
        "depositpaid": True,
        "bookingdates": {
            "checkin": checkin.isoformat(),
            "checkout": checkout.isoformat(),
        },
        "additionalneeds": "Breakfast",
    }

    resp = requests.post(
        f"{BOOKER_URL}/booking",
        json=payload,
        headers={"Accept": "application/json"},
        timeout=TIMEOUT,
    )

    # Server crash (5xx) ko validation bug (xfail) mein mask mat hone do
    if resp.status_code >= 500:
        raise RuntimeError(f"Server error {resp.status_code}: {resp.text!r}")

    # Assert hamesha 'jo hona chahiye' — actual bug nahi
    assert resp.status_code in (400, 422), (
        f"Expected 400/422 for totalprice='abc', got {resp.status_code}. Body: {resp.text!r}"
    )