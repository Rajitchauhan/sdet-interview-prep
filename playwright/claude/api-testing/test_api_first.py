#1 -  /ping test: status assert karo. Phir ek comment mein likho ki ye bug hai ya nahi,
# aur company mein tum is situation mein kya karoge.
# (Hint: pytest ka xfail dhoondh sakte ho, par zaroori nahi.)
# 2 - Filter test: pehle koi ek real booking ID lo, uski details lao,
# phir usi booking ka firstname + lastname params= mein daal kar /booking ko filter karo. 
# Assert karo ki tumhari ID result mein hai. Socho ki wo galat results bhi to nahi de raha. 
# Ise kaise check karoge?
# 3 - Negative test: aisi ID jo exist nahi karti (jaise 999999999).
# Status 404 assert karo, aur ye bhi check karo ki body JSON nahi hai, 
# bina .json() call kiye.

import pytest
import requests

@pytest.mark.xfail(reason="BUG-101: /ping returns 201 instead of 200")
def test_ping_api():
    BASE_URL = "https://restful-booker.herokuapp.com"
    TIMEOUT = 10
    res = requests.get(f"{BASE_URL}/ping" , timeout=TIMEOUT)
    
    status = res.status_code
    print(status)
    assert status == 200 , f"status code {status} , not getting data"
    #iska 201 aa rha hai aana chahiye tha 200 , abhi mene bhi 201 bcz test pass hua ye dekhna tha 
    # , mujhe ye bug hi lagat hai
   
   
def test_api_filter():
    BASE_URL = "https://restful-booker.herokuapp.com"
    TIMEOUT = 10
    responce = requests.get(f"{BASE_URL}/booking" , timeout=TIMEOUT)  
    booking_id = responce.json()[0]["bookingid"]
    print(f"booking id : {booking_id}")
    res = requests.get(f"{BASE_URL}/booking/{booking_id}" , params={"firstname": "RK", "lastname": "chauhan"} , timeout=TIMEOUT)
    
    assert booking_id in res.json()
    assert res.status_code == 200 , f"Got {res.status_code}: {res.text[:200]}"
    
    