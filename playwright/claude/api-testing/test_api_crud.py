# Part A: Happy path

# 1 - get_token() naam ka ek chhota function banao jo token lautaye.
# 2 - test_booking_full_lifecycle: unique naam se booking banao → GET se verify → 
# PUT se lastname aur totalprice badlo → PATCH se sirf additionalneeds badlo →
# har step ke baad poori booking compare karo → DELETE → GET 404. Cleanup try/finally mein.

# Part B: Negative tests
# 3. Bina token ke PUT: "jo hona chahiye" (401) ke hisaab se test likho,
# xfail(strict=True) ke saath.
# 4. Galat password se /auth: assert karo ki token nahi mila.
# 5. Ek hi booking ko do baar delete karo. Doosri baar ka status note karo,
# aur ek line mein likho ki kya aana chahiye tha.

# Code + pytest output bhejna, main line-by-line check karunga.
# Uske baad Block 4 mein dekhenge ki ye sab code (token, BASE,
# headers) har test mein repeat kyun nahi karna chahiye, yani Session + API client class,
# POM ka API version.

from datetime import date, timedelta
import uuid

import pytest
import requests

BASE_URL = "https://restful-booker.herokuapp.com"
TIMEOUT = 15


def make_booking_payload(**overrides) -> dict:
    checkin = date.today() + timedelta(days=2)
    checkout = date.today() + timedelta(days=5)

    payload = {
        "firstname": f"RK_{uuid.uuid4().hex[:6]}",
        "lastname": "Chauhan",
        "totalprice": 1500,
        "depositpaid": True,
        "bookingdates": {
            "checkin": checkin.isoformat(),
            "checkout": checkout.isoformat(),
        },
        "additionalneeds": "Breakfast",
    }
    payload.update(overrides)
    return payload


# --- Part A: Happy Path ---

# 1. Auth token helper
def get_token() -> str:
    resp = requests.post(
        f"{BASE_URL}/auth",
        json={"username": "admin", "password": "password123"},
        timeout=TIMEOUT,
    )
    assert resp.status_code == 200, (
        f"POST /auth expected 200, got {resp.status_code}: {resp.text!r}"
    )

    token = resp.json().get("token")
    assert token, f"Expected non-empty token in /auth response, got {resp.text!r}"
    return token


# 2. Full CRUD lifecycle (POST -> GET -> PUT -> PATCH -> DELETE -> GET 404)
def test_booking_full_lifecycle():
    payload = make_booking_payload()
    token = get_token()
    headers = {"Accept": "application/json"}
    auth_headers = {"Accept": "application/json", "Cookie": f"token={token}"}

    booking_id = None
    deleted = False

    try:
        # CREATE (POST)
        post_resp = requests.post(
            f"{BASE_URL}/booking",
            json=payload,
            headers=headers,
            timeout=TIMEOUT,
        )
        assert post_resp.status_code == 200, (
            f"POST /booking expected 200, got {post_resp.status_code}: {post_resp.text!r}"
        )
        post_body = post_resp.json()
        booking_id = post_body["bookingid"]
        assert post_body["booking"] == payload, (
            f"POST mismatch: expected {payload!r}, got {post_body['booking']!r}"
        )

        # READ (GET)
        get_resp = requests.get(
            f"{BASE_URL}/booking/{booking_id}",
            headers=headers,
            timeout=TIMEOUT,
        )
        assert get_resp.status_code == 200, (
            f"GET after POST expected 200, got {get_resp.status_code}: {get_resp.text!r}"
        )
        assert get_resp.json() == payload, (
            f"GET after POST mismatch: expected {payload!r}, got {get_resp.json()!r}"
        )

        # FULL UPDATE (PUT): lastname aur totalprice badlo
        put_payload = {
            **payload,
            "lastname": "Verma",
            "totalprice": 2500,
        }
        put_resp = requests.put(
            f"{BASE_URL}/booking/{booking_id}",
            json=put_payload,
            headers=auth_headers,
            timeout=TIMEOUT,
        )
        assert put_resp.status_code == 200, (
            f"PUT expected 200, got {put_resp.status_code}: {put_resp.text!r}"
        )
        assert put_resp.json() == put_payload, (
            f"PUT response mismatch: expected {put_payload!r}, got {put_resp.json()!r}"
        )

        put_get_resp = requests.get(
            f"{BASE_URL}/booking/{booking_id}",
            headers=headers,
            timeout=TIMEOUT,
        )
        assert put_get_resp.status_code == 200
        assert put_get_resp.json() == put_payload, (
            f"GET after PUT mismatch: expected {put_payload!r}, got {put_get_resp.json()!r}"
        )

        # PARTIAL UPDATE (PATCH): sirf additionalneeds badlo
        patch_changes = {"additionalneeds": "Late Checkout"}
        expected_after_patch = {**put_payload, **patch_changes}
        patch_resp = requests.patch(
            f"{BASE_URL}/booking/{booking_id}",
            json=patch_changes,
            headers=auth_headers,
            timeout=TIMEOUT,
        )
        assert patch_resp.status_code == 200, (
            f"PATCH expected 200, got {patch_resp.status_code}: {patch_resp.text!r}"
        )
        assert patch_resp.json() == expected_after_patch, (
            f"PATCH response mismatch: expected {expected_after_patch!r}, got {patch_resp.json()!r}"
        )

        patch_get_resp = requests.get(
            f"{BASE_URL}/booking/{booking_id}",
            headers=headers,
            timeout=TIMEOUT,
        )
        assert patch_get_resp.status_code == 200
        assert patch_get_resp.json() == expected_after_patch, (
            f"GET after PATCH mismatch: expected {expected_after_patch!r}, got {patch_get_resp.json()!r}"
        )

        # DELETE (Restful-Booker returns 201 Created)
        del_resp = requests.delete(
            f"{BASE_URL}/booking/{booking_id}",
            headers=auth_headers,
            timeout=TIMEOUT,
        )
        assert del_resp.status_code == 201, (
            f"DELETE expected 201, got {del_resp.status_code}: {del_resp.text!r}"
        )
        deleted = True

        # VERIFY GONE (GET 404)
        after_del_resp = requests.get(
            f"{BASE_URL}/booking/{booking_id}",
            headers=headers,
            timeout=TIMEOUT,
        )
        assert after_del_resp.status_code == 404, (
            f"GET after DELETE expected 404, got {after_del_resp.status_code}: {after_del_resp.text!r}"
        )
    finally:
        # finally mein assert nahi lagate taaki test ka asli failure traceback mask na ho
        if booking_id is not None and not deleted:
            try:
                cleanup_resp = requests.delete(
                    f"{BASE_URL}/booking/{booking_id}",
                    headers=auth_headers,
                    timeout=TIMEOUT,
                )
                if cleanup_resp.status_code not in (201, 405):
                    print(f"[cleanup warning] booking_id={booking_id}: {cleanup_resp.status_code}")
            except Exception as exc:
                print(f"[cleanup warning] booking_id={booking_id}: {exc}")


# --- Part B: Negative Tests ---

# 3. Bina token ke PUT (expected 401; Restful-Booker typically returns 403)
@pytest.mark.xfail(
    strict=True,
    raises=AssertionError,
    reason="BUG: Restful-Booker typically returns 403 Forbidden instead of 401 Unauthorized without auth token",
)
def test_put_without_token_returns_401():
    payload = make_booking_payload()
    headers = {"Accept": "application/json"}
    booking_id = None

    try:
        # Setup failure ko RuntimeError rakha hai taaki xfail(raises=AssertionError) use mask na kare
        post_resp = requests.post(
            f"{BASE_URL}/booking",
            json=payload,
            headers=headers,
            timeout=TIMEOUT,
        )
        if post_resp.status_code != 200:
            raise RuntimeError(f"Setup POST failed: {post_resp.status_code} {post_resp.text!r}")

        booking_id = post_resp.json()["bookingid"]

        put_payload = {**payload, "lastname": "UnauthorizedEdit"}
        put_resp = requests.put(
            f"{BASE_URL}/booking/{booking_id}",
            json=put_payload,
            headers=headers,  # Intentionally bina Cookie token ke
            timeout=TIMEOUT,
        )
        if put_resp.status_code >= 500:
            raise RuntimeError(f"Server error during PUT: {put_resp.status_code} {put_resp.text!r}")

        assert put_resp.status_code == 401, (
            f"Expected 401 Unauthorized without token, got {put_resp.status_code}: {put_resp.text!r}"
        )
    finally:
        if booking_id is not None:
            try:
                cleanup_token = get_token()
                requests.delete(
                    f"{BASE_URL}/booking/{booking_id}",
                    headers={"Cookie": f"token={cleanup_token}"},
                    timeout=TIMEOUT,
                )
            except Exception as exc:
                print(f"[cleanup warning] booking_id={booking_id}: {exc}")


# 4. Galat password se /auth
def test_auth_wrong_password_returns_no_token():
    resp = requests.post(
        f"{BASE_URL}/auth",
        json={"username": "admin", "password": "wrong_password"},
        timeout=TIMEOUT,
    )
    # Note: Real APIs typically return 401, jabki Restful-Booker 200 + {"reason": "Bad credentials"} deta hai
    assert resp.status_code == 200, (
        f"Expected 200 from Restful-Booker /auth, got {resp.status_code}: {resp.text!r}"
    )

    data = resp.json()
    assert "token" not in data, f"Expected no token on wrong password, got {data!r}"
    assert data.get("reason") == "Bad credentials", (
        f"Expected reason='Bad credentials', got {data!r}"
    )


# 5. Ek hi booking ko do baar DELETE karo
def test_double_delete_booking():
    payload = make_booking_payload()
    token = get_token()
    auth_headers = {"Accept": "application/json", "Cookie": f"token={token}"}

    booking_id = None
    first_deleted = False

    try:
        post_resp = requests.post(
            f"{BASE_URL}/booking",
            json=payload,
            headers={"Accept": "application/json"},
            timeout=TIMEOUT,
        )
        assert post_resp.status_code == 200, (
            f"Setup POST failed: {post_resp.status_code} {post_resp.text!r}"
        )
        booking_id = post_resp.json()["bookingid"]

        first_del = requests.delete(
            f"{BASE_URL}/booking/{booking_id}",
            headers=auth_headers,
            timeout=TIMEOUT,
        )
        assert first_del.status_code == 201, (
            f"First DELETE expected 201, got {first_del.status_code}: {first_del.text!r}"
        )
        first_deleted = True

        second_del = requests.delete(
            f"{BASE_URL}/booking/{booking_id}",
            headers=auth_headers,
            timeout=TIMEOUT,
        )
        print(f"\n[Q5] Second DELETE status: {second_del.status_code} ({second_del.text!r})")

        # Restful-Booker typically 405 deta hai; apne live run mein exact status verify karna
        assert second_del.status_code == 405, (
            f"Expected Restful-Booker quirk 405 on second DELETE, got {second_del.status_code}: {second_del.text!r}"
        )
    finally:
        if booking_id is not None and not first_deleted:
            try:
                requests.delete(
                    f"{BASE_URL}/booking/{booking_id}",
                    headers=auth_headers,
                    timeout=TIMEOUT,
                )
            except Exception as exc:
                print(f"[cleanup warning] booking_id={booking_id}: {exc}")