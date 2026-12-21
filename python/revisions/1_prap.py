raw = [
    " Sauce Labs Backpack | $29.99 | Qty: 2 | 08 Dec 2026",
    "Bike Light|$9.99|Qty: 1|15 Jan 2026",
    "Fleece   Jacket | $49.99 | Qty:  | 01 Mar 2026",
    "Onesie | $1,299.00 | Qty: 3 | 20 Feb 2026",
    "",
]

from decimal import Decimal
from datetime import date, datetime
# 1 - parse_line(line) likho jo (name, price: Decimal, qty: int, date) return kare. 
# Name ke extra spaces normalize hon. Qty missing ho toh ValueError aaye, 
# aisa message jo batayein kaunsi line aur kya galat hai.

def parse_line(line):
    
    raw_lines  =  [lines.strip() for lines in line.split("|") ]
    if len(raw_lines) != 4:
        raise ValueError(f"lines is not equal to 4 , got {len(raw_lines)} {line!r}")
    
    raw_name, raw_price, raw_qty, raw_date = raw_lines
    name = " ".join(raw_name.split())
    # print(name)
    price = Decimal(raw_price.removeprefix("$").replace("," , ""))
    qty = raw_qty.removeprefix("Qty:").strip()
   
    if not qty:
        raise ValueError(f"qty is empty  , {len(raw_lines)} , {line!r}")

    qty = int(qty)
    
    print(raw_date)
    date = datetime.strptime(raw_date , "%d %b %Y").date()
    print(date)
    
    return name, price, qty, date



for line in raw:
    try:
        # Har ek 'line' (string) ko argument banakar bhej rahe hain
        data = parse_line(line)
        # print("Success:", data)
    except ValueError as err:
        # Jahan Qty missing hai ya line khali hai, wahan program rukega nahi, error print hoga
        print("Error:", err)



# 2 - parse_all(raw) likho: khaali line skip kare, kharab lines ko errors list mein daale (crash na ho), aur (items, errors) return kare.
# 3 - Assert karo ki items date ke hisaab se sorted nahi hain, aur failure message mein dates !r ke saath dikhein.
# 4 - Report print karo: name 22 width left-aligned, price × qty 2 decimals right-aligned, end mein grand total (Decimal mein).
# 5 - env_flag(name, default=False) likho jo "False", " yes ", "0", aur unset variable sab sahi handle kare.