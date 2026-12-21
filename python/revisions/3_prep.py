api = {
    "data": {"products": [
        {"id": 1, "name": "Backpack", "price": "29.99", "tags": ["bag"]},
        {"id": 2, "name": "Bike Light", "price": "9.99", "tags": []},
        {"id": 3, "name": "Backpack", "price": "29.99", "tags": ["bag", "sale"]},
        {"id": 4, "name": "Onesie", "price": None},
    ]},
}
ui_names = ["Backpack", "Onesie", "Fleece Jacket"]

# names_from_api(api) likho: data → products ki naam wali list de. Agar data ya products key hi na ho toh ValueError (message mein kya missing hai).
# Duplicates (naam do baar) Counter se dhoondho, aur list batao.
# UI aur API ke naamon ko set se compare karo: missing_in_ui, extra_in_ui.
# by_id = {p["id"]: p for p in products} banao. by_id[2]["name"] aur by_id.get(9) ka fark ek comment mein likho.
# price jo None hai (id 4) usko bina crash kiye handle karo, aur {name: float(price)} dict bana ke dikhao, jahan price missing ho wo errors list mein jaaye.
# Bug dhoondho: DEFAULT = {"tags": []} use karke 2 tests simulate karo, jahan ek ne DEFAULT["tags"].append("x") kiya. Dikhao ki dusre ko galat data mila, phir deepcopy se fix karo.


def no_negative(func):
    def wrapper(*args, **kwargs):
        # Yahan apna logic likhein:
        # 1. func call karein aur res save karein
        # 2. Check karein: if res < 0: ...
        res = func(*args , **kwargs)
        if res < 0 :
            print("Negative allowed nahi hai... -> 0")
            return 0
            
        return func(*args , **kwargs)
    return wrapper

@no_negative
def subtract(a, b):
    return a - b

print(subtract(10, 4))  # Output: 6
print(subtract(5, 12))  # Output: Negative allowed nahi hai... -> 0
