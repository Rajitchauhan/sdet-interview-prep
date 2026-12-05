# 🎮 MAIN MATCH — ROUND 2: The Flaky API & The Hidden Wrapper

**Mode:** Pattern Lock & Code Construction (Easy-Medium)  
**Topic:** Python Decorators, `*args` / `**kwargs`, and `functools.wraps`

---

## 🎬 सीन (Scenario)

प्रोडक्शन में जब हम किसी थर्ड-पार्टी API या नेटवर्क कॉल को टेस्ट करते हैं, तो कभी-कभी नेटवर्क झटके की वजह से कॉल पहली बार में `ConnectionError` दे देती है, लेकिन दूसरी या तीसरी बार में चल जाती है।

तुम्हारी टीम के पास 15 अलग-अलग फंक्शन्स हैं (जैसे `fetch_user(user_id)`, `create_order(item, qty=2)` आदि)। हम हर फंक्शन के अंदर बार-बार `for` लूप और `try...except` नहीं लिखना चाहते।

---

## 🐞 Aarav का मौजूदा कोड

Aarav ने एक छोटा-सा जुगाड़ लिखा है, लेकिन उसमें **2 बड़ी गलतियाँ** हैं:

```python
def retry_twice(func):
    def wrapper():
        for attempt in range(2):
            try:
                return func()
            except ConnectionError:
                print("Retrying...")
        return func()  # आखिरी कोशिश
    return wrapper

@retry_twice
def get_payment_status(order_id, currency="INR"):
    print(f"Checking {order_id} in {currency}")
    raise ConnectionError("Network timeout")
```

---

## 🏆 तुम्हारी चुनौती (Win Condition)

1. **गलती पकड़ो:** ऊपर के कोड में जब `get_payment_status(101, currency="USD")` को कॉल किया जाएगा, तो वह `ConnectionError` से पहले ही एक दूसरे एरर से क्रैश हो जाएगा—**क्यों?**

2. **समाधान लिखो:** `retry_twice` डेकोरेटर को इस तरह सुधारो कि वह **किसी भी फंक्शन** (चाहे उसमें कितने भी positional या keyword arguments हों) के साथ काम करे, और फेल होने पर कुल 3 बार कोशिश करके आखिरी में असली एरर फेंके।

3. **Secret Key (+1 Bonus Piece):** Python के `functools` मॉड्यूल का एक खास डेकोरेटर होता है जिसे `wrapper` के ऊपर लगाया जाता है ताकि असली फंक्शन का नाम (`__name__`) और डॉकस्ट्रिंग गायब न हो जाए। अगर तुम उसे पहचान कर अपने कोड में लगा देते हो, तो **+1 Bonus Piece** सीधा तुम्हारा!

---

## 🎁 Reward

**सही लॉजिक और वर्किंग डेकोरेटर पर +2 Pieces** + **+1 Bonus Piece** (Secret Key के लिए)।
