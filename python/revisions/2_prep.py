rows = [
    "Sauce Labs Backpack, $29.99",
    "Sauce Labs Bike Light, $9.99",
    "sauce labs onesie, $7.99",
    "Test.allTheThings() T-Shirt (Red), $15.99",
]

# 1 - parse_rows(rows) likho jo [{"name": ..., "price": float}, ...] deta hai.
#   Comma pe rsplit(", ", 1) use karo (kyun rsplit, split nahi,
#   ye wajah ek comment mein likho).

# 1. parse_rows(rows)
def parse_rows(rows: list[str]) -> list[dict]:
    items = []
    for row in rows:
        # rsplit(", ", 1) right side se sirf aakhiri comma par split karta hai.
        # Agar product ke naam mein comma aa jaye (jaise "Shirt, Red, Large, $15.99"),
        # toh normal split(", ") naam ko tod dega, jabki rsplit price ko safely alag rakhta hai.
        name, price_str = row.rsplit(", ", 1)
        items.append({
            "name": name.strip(),
            "price": float(price_str.strip().removeprefix("$")),
        })
    return items
    

# 2 - is_sorted(values) likho jo zip aur all se kaam kare, aur khaali list pe False return kare
# (ya assertion de).
# 3 - by_price, by_name_ci (case-insensitive naam), 
# by_price_then_name: teeno ke liye sorted(...) aur key= likho.
# 4 - cheapest(items, n) likho jo n sabse sasti items ke naam ki list de, 
# bina poori list sort kiye (hint: heapq.nsmallest ya sort + slice, 
# dono likho aur batao tum kaunsa rakhoge aur kyun).
# 5 - UI list aur API list compare karo (API wali mein ek price galat rakho) 
#   aur zip + enumerate se batao kahan farak hai.