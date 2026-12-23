# SDET Interview Prep: Process + Top 50 DSA & Python Questions (0-2 saal experience)

*21 Dec 2026 tak ke interview experiences (2025-2026) ke basis pe. Sab code Python 3 me hai aur test kiya hua hai.*

---

## 1. Kya har company me process same hota hai?

**Nahi.** Process company ke type pe depend karta hai. Lekin 3 cheezein lagbhag har jagah poochi jaati hain: **basic DSA (arrays/strings)**, **testing concepts**, aur **automation (Selenium/API)**.

| Company type | Examples | Rounds (typical) | DSA level |
|---|---|---|---|
| Service / agency contract roles | TCS, Infosys, Cognizant, TeamLease/Quess ke clients | 1-2 technical + HR. Testing theory, Selenium, basic coding, SQL | Bahut easy: string reverse, palindrome, primes, duplicates |
| Mid-size / startups | Coditas, HashedIn, Nykaa | Aptitude/OA → technical (DSA + SQL + API) → project/manager | Easy, kabhi Easy-Medium |
| Product companies | PhonePe, Swiggy, Zomato, BrowserStack | DSA round → framework design / take-home assignment → manager → HR | Easy-Medium (LeetCode level) |
| Big tech | Amazon SDET | OA → 3-4 rounds: DSA medium, test design, low-level design, behavioural | Medium |

**2025-2026 ke real examples:**
- **Nykaa SDET (Nov 2026):** OA me aptitude + 2 DSA. Technical round me *Remove Duplicates from Sorted Array*, *Longest Substring Without Repeating Characters*, SQL *Employees Earning More Than Their Managers*, HTTP methods aur API testing. ([source](https://leetcode.com/discuss/post/8604928/nykaa-interview-experience-sdet-qa-autom-r1xh/))
- **PhonePe SDET (Jun 2025):** *Longest Common Prefix*, *Sliding Window Maximum*, *Longest Common Subsequence*, *Longest Substring Without Repeating*. Phir framework, flaky tests, CI/CD, JMeter aur test plan pe baat. ([source](https://www.jointaro.com/interviews/companies/phonepe/experiences/software-development-engineer-in-test-sdet-pune-june-1-2025-accepted-offer-positive-c378a04f))
- **Coditas Associate SDET (Oct 2025, fresher level):** String manipulation, 1-100 tak primes, salary wali SQL query, smoke vs sanity vs regression, bug report. ([source](https://www.jointaro.com/interviews/companies/coditas/experiences/associate-sdet-india-october-1-2025-accepted-offer-positive-3f2df443/))
- **Swiggy SDET (Apr 2025):** Easy-Medium LeetCode (arrays/strings), RestAssured framework design, "WhatsApp chat ke test cases likho". ([source](https://www.jointaro.com/interviews/companies/swiggy/experiences/software-development-engineer-in-test-sdet-india-april-1-2025-declined-offer-positive-1241e3fe))
- **BrowserStack SDET (Oct 2025):** 2 ghante ka assignment: e-commerce site pe search, sort aur filter automate karke assert karna. Sath me anagram aur array DSA. ([source](https://www.jointaro.com/interviews/companies/browserstack/experiences/software-development-engineer-in-test-sdet-mumbai-maharashtra-october-12-2025-no-offer-negative-b48654fb/))

## 2. DSA kis level ka?

0-2 saal ke liye **Easy se Easy-Medium**. Ye topics 80% cover kar lete hain:

1. **Strings:** reverse, palindrome, anagram, frequency count, first non-repeating char
2. **Arrays:** two sum, duplicates, missing number, rotate, move zeros, Kadane
3. **HashMap / Set:** counting, lookup
4. **Two pointers + Sliding window:** longest substring, remove duplicates
5. **Stack:** valid parentheses
6. **Thoda sa:** binary search, linked list reverse, basic DP (Fibonacci, LCS)

Graphs, trees ke hard sawal aur advanced DP 0-2 saal ke SDET me rare hain (Amazon jaisi companies chhod ke).

**Tip:** Interview me pehle brute force bolo, phir optimize karo, aur time/space complexity zaroor batao. SDET me **edge cases** (empty input, ek element, duplicates, negative numbers) bolna extra points deta hai, kyunki tester ka kaam hi yahi hai.

## 3. Python kis level ka?

- Core: list/tuple/dict/set, string methods, slicing, comprehensions
- Functions: `*args/**kwargs`, lambda, decorators, generators
- OOP: class, inheritance, `@staticmethod` / `@classmethod`
- Error handling, file handling (JSON/CSV)
- Testing: **pytest** (fixtures, parametrize), `requests` se API testing
- Kabhi kabhi: GIL, shallow vs deep copy, mutable default argument trap

---

## Part A: Top 30 DSA questions (Python solutions)

### 1. String reverse karo (bina slicing ke bhi)
```python
def reverse_string(s):
    chars = list(s)
    l, r = 0, len(chars) - 1
    while l < r:
        chars[l], chars[r] = chars[r], chars[l]
        l += 1; r -= 1
    return "".join(chars)

assert reverse_string("hello") == "olleh"
assert reverse_string("") == ""
# Shortcut: s[::-1]. Time O(n), Space O(n)
```

### 2. Palindrome check (sirf letters/digits, case ignore)
```python
def is_palindrome(s):
    l, r = 0, len(s) - 1
    while l < r:
        if not s[l].isalnum(): l += 1; continue
        if not s[r].isalnum(): r -= 1; continue
        if s[l].lower() != s[r].lower(): return False
        l += 1; r -= 1
    return True

assert is_palindrome("A man, a plan, a canal: Panama")
assert not is_palindrome("race a car")
# Time O(n), Space O(1)
```

### 3. Do strings anagram hain?
```python
from collections import Counter

def is_anagram(a, b):
    return Counter(a) == Counter(b)

assert is_anagram("listen", "silent")
assert not is_anagram("rat", "car")
# Alternate: sorted(a) == sorted(b) -> O(n log n). Counter -> O(n)
```

### 4. Pehla non-repeating character
```python
from collections import Counter

def first_unique_char(s):
    count = Counter(s)
    for i, ch in enumerate(s):
        if count[ch] == 1:
            return i
    return -1

assert first_unique_char("leetcode") == 0
assert first_unique_char("loveleetcode") == 2
assert first_unique_char("aabb") == -1
```

### 5. Har character ki frequency (bina Counter ke)
```python
def char_frequency(s):
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    return freq

assert char_frequency("banana") == {"b": 1, "a": 3, "n": 2}
```

### 6. Sentence ke words reverse karo
```python
def reverse_words(s):
    return " ".join(s.split()[::-1])

assert reverse_words("  the sky  is blue ") == "blue is sky the"
# split() extra spaces khud hata deta hai
```

### 7. Sorted array se duplicates hatao (in-place, unique count return) [Nykaa 2026]
```python
def remove_duplicates(nums):
    if not nums:
        return 0
    k = 1
    for i in range(1, len(nums)):
        if nums[i] != nums[k - 1]:
            nums[k] = nums[i]
            k += 1
    return k

arr = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
k = remove_duplicates(arr)
assert k == 5 and arr[:k] == [0, 1, 2, 3, 4]
# Two pointers, Time O(n), Space O(1)
```

### 8. Two Sum (indices return karo)
```python
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i
    return []

assert two_sum([2, 7, 11, 15], 9) == [0, 1]
assert two_sum([3, 2, 4], 6) == [1, 2]
# HashMap, Time O(n)
```

### 9. 0..n me missing number
```python
def missing_number(nums):
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)

assert missing_number([3, 0, 1]) == 2
assert missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
```

### 10. Second largest number (sort ke bina)
```python
def second_largest(nums):
    first = second = None
    for n in nums:
        if first is None or n > first:
            first, second = n, first
        elif n != first and (second is None or n > second):
            second = n
    return second

assert second_largest([10, 5, 20, 20, 8]) == 10
assert second_largest([5, 5]) is None
# Edge case: sab same ho to None
```

### 11. Zeros ko end me move karo (order same rakho)
```python
def move_zeros(nums):
    pos = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[pos], nums[i] = nums[i], nums[pos]
            pos += 1
    return nums

assert move_zeros([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]
```

### 12. Array ko k step right rotate karo
```python
def rotate(nums, k):
    n = len(nums)
    if n == 0:
        return nums
    k %= n
    nums[:] = nums[-k:] + nums[:-k] if k else nums
    return nums

assert rotate([1, 2, 3, 4, 5, 6, 7], 3) == [5, 6, 7, 1, 2, 3, 4]
assert rotate([1, 2], 4) == [1, 2]
# k %= n zaroori hai jab k > n
```

### 13. Maximum subarray sum (Kadane)
```python
def max_subarray(nums):
    best = cur = nums[0]
    for n in nums[1:]:
        cur = max(n, cur + n)
        best = max(best, cur)
    return best

assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
assert max_subarray([-3, -1, -2]) == -1
```

### 14. Best time to buy and sell stock (ek baar)
```python
def max_profit(prices):
    min_price = float("inf")
    profit = 0
    for p in prices:
        min_price = min(min_price, p)
        profit = max(profit, p - min_price)
    return profit

assert max_profit([7, 1, 5, 3, 6, 4]) == 5
assert max_profit([7, 6, 4, 3, 1]) == 0
```

### 15. Longest substring without repeating characters [Nykaa 2026, PhonePe 2025]
```python
def length_of_longest_substring(s):
    last = {}
    start = best = 0
    for i, ch in enumerate(s):
        if ch in last and last[ch] >= start:
            start = last[ch] + 1
        last[ch] = i
        best = max(best, i - start + 1)
    return best

assert length_of_longest_substring("abcabcbb") == 3
assert length_of_longest_substring("bbbbb") == 1
assert length_of_longest_substring("pwwkew") == 3
assert length_of_longest_substring("") == 0
# Sliding window, Time O(n)
```

### 16. Longest common prefix [PhonePe 2025]
```python
def longest_common_prefix(strs):
    if not strs:
        return ""
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
    return prefix

assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"
assert longest_common_prefix(["dog", "racecar", "car"]) == ""
```

### 17. Valid parentheses
```python
def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack

assert is_valid("()[]{}")
assert not is_valid("(]")
assert not is_valid("([)]")
assert is_valid("{[]}")
```

### 18. Do sorted arrays merge karo
```python
def merge_sorted(a, b):
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    return out + a[i:] + b[j:]

assert merge_sorted([1, 3, 5], [2, 4, 6, 8]) == [1, 2, 3, 4, 5, 6, 8]
```

### 19. Binary search
```python
def binary_search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

assert binary_search([-1, 0, 3, 5, 9, 12], 9) == 4
assert binary_search([-1, 0, 3, 5, 9, 12], 2) == -1
# Time O(log n). Sirf sorted array pe
```

### 20. Fibonacci (iterative, n-th number)
```python
def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

assert [fib(i) for i in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
# Recursion O(2^n) hoti hai; iterative O(n), O(1) space
```

### 21. 1 se n tak prime numbers [Coditas 2025]
```python
def primes_upto(n):
    if n < 2:
        return []
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, n + 1, i):
                is_prime[j] = False
    return [i for i, p in enumerate(is_prime) if p]

assert primes_upto(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
assert len(primes_upto(100)) == 25
# Sieve of Eratosthenes, O(n log log n)
```

### 22. Group anagrams
```python
from collections import defaultdict

def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        groups["".join(sorted(w))].append(w)
    return list(groups.values())

res = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
assert sorted(map(sorted, res)) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
```

### 23. Array me duplicates dhoondo
```python
def find_duplicates(nums):
    seen, dups = set(), set()
    for n in nums:
        if n in seen:
            dups.add(n)
        seen.add(n)
    return sorted(dups)

assert find_duplicates([4, 3, 2, 7, 8, 2, 3, 1]) == [2, 3]
```

### 24. Merge overlapping intervals
```python
def merge_intervals(intervals):
    intervals.sort(key=lambda x: x[0])
    out = []
    for start, end in intervals:
        if out and start <= out[-1][1]:
            out[-1][1] = max(out[-1][1], end)
        else:
            out.append([start, end])
    return out

assert merge_intervals([[1, 3], [8, 10], [2, 6], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
```

### 25. Linked list reverse karo
```python
class Node:
    def __init__(self, val, next=None):
        self.val, self.next = val, next

def reverse_list(head):
    prev = None
    while head:
        head.next, prev, head = prev, head, head.next
    return prev

def to_list(head):
    out = []
    while head:
        out.append(head.val); head = head.next
    return out

head = Node(1, Node(2, Node(3, Node(4))))
assert to_list(reverse_list(head)) == [4, 3, 2, 1]
```

### 26. Linked list me cycle hai? (Floyd's slow/fast pointer)
```python
class Node:
    def __init__(self, val, next=None):
        self.val, self.next = val, next

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False

a, b, c = Node(1), Node(2), Node(3)
a.next, b.next = b, c
assert not has_cycle(a)
c.next = a
assert has_cycle(a)
```

### 27. Sliding window maximum [PhonePe 2025]
```python
from collections import deque

def max_sliding_window(nums, k):
    dq, out = deque(), []          # dq me indices, values decreasing order me
    for i, n in enumerate(nums):
        while dq and nums[dq[-1]] < n:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out

assert max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
# Time O(n)
```

### 28. Longest common subsequence (DP) [PhonePe 2025]
```python
def lcs(a, b):
    prev = [0] * (len(b) + 1)
    for ch in a:
        cur = [0]
        for j, ch2 in enumerate(b):
            cur.append(prev[j] + 1 if ch == ch2 else max(prev[j + 1], cur[j]))
        prev = cur
    return prev[-1]

assert lcs("abcde", "ace") == 3
assert lcs("abc", "def") == 0
# Time O(m*n), Space O(n) (sirf do rows)
```

### 29. Product of array except self (division ke bina)
```python
def product_except_self(nums):
    n = len(nums)
    out = [1] * n
    left = 1
    for i in range(n):
        out[i] = left
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):
        out[i] *= right
        right *= nums[i]
    return out

assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
```

### 30. String compression ("aaabbc" -> "a3b2c1")
```python
def compress(s):
    if not s:
        return ""
    out, count = [], 1
    for i in range(1, len(s) + 1):
        if i < len(s) and s[i] == s[i - 1]:
            count += 1
        else:
            out.append(f"{s[i - 1]}{count}")
            count = 1
    return "".join(out)

assert compress("aaabbc") == "a3b2c1"
assert compress("a") == "a1"
```

---

## Part B: Top 20 Python questions (SDET ke liye)

### 31. List vs Tuple vs Set vs Dict
- **List** `[1,2]`: ordered, mutable, duplicates allowed.
- **Tuple** `(1,2)`: ordered, **immutable**, dict key ban sakta hai, thoda fast.
- **Set** `{1,2}`: unordered, unique values, lookup O(1).
- **Dict** `{"a":1}`: key-value, Python 3.7+ me insertion order maintain hota hai, lookup O(1).

### 32. Mutable vs Immutable
Immutable: `int, float, str, tuple, frozenset`. Mutable: `list, dict, set`. Immutable object "change" karne pe naya object banta hai.
```python
s = "abc"
old_id = id(s)
s += "d"
assert id(s) != old_id      # naya string object bana

lst = [1]
old_id = id(lst)
lst.append(2)
assert id(lst) == old_id    # wahi list change hui
```

### 33. `is` vs `==`
`==` value compare karta hai, `is` check karta hai ki dono **same object** hain ya nahi. `None` ke liye hamesha `is None` use karo.
```python
a = [1, 2]; b = [1, 2]; c = a
assert a == b and a is not b
assert a is c
```

### 34. Shallow copy vs Deep copy
```python
import copy
orig = [[1, 2], [3]]
shallow = copy.copy(orig)
deep = copy.deepcopy(orig)
orig[0].append(99)
assert shallow[0] == [1, 2, 99]   # andar ki list share hoti hai
assert deep[0] == [1, 2]          # poori nayi copy
```
Test data ke saath kaam karte waqt deep copy zaroori hoti hai, warna ek test dusre test ka data bigaad deta hai.

### 35. `*args` aur `**kwargs`
```python
def log(*args, **kwargs):
    return args, kwargs

assert log(1, 2, env="qa") == ((1, 2), {"env": "qa"})
```
`*args` = extra positional arguments ka tuple, `**kwargs` = extra keyword arguments ka dict.

### 36. Mutable default argument trap (bahut poocha jata hai)
```python
def add_bad(item, bucket=[]):
    bucket.append(item)
    return bucket

assert add_bad(1) == [1]
assert add_bad(2) == [1, 2]     # surprise! wahi list reuse hui

def add_good(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

assert add_good(1) == [1] and add_good(2) == [2]
```
Default value function define hote waqt **ek baar** banti hai.

### 37. List comprehension, dict comprehension
```python
squares = [x * x for x in range(6) if x % 2 == 0]
assert squares == [0, 4, 16]
lengths = {w: len(w) for w in ["qa", "sdet"]}
assert lengths == {"qa": 2, "sdet": 4}
```

### 38. lambda, map, filter, sorted with key
```python
nums = [5, 2, 8, 1]
assert list(map(lambda x: x * 2, nums)) == [10, 4, 16, 2]
assert list(filter(lambda x: x > 2, nums)) == [5, 8]
users = [{"name": "b", "age": 30}, {"name": "a", "age": 25}]
assert [u["name"] for u in sorted(users, key=lambda u: u["age"])] == ["a", "b"]
```

### 39. Decorator kya hai? Retry decorator likho (flaky tests ke liye)
Decorator ek function hai jo dusre function ko wrap karke uska behaviour badalta hai, bina uska code chhede.
```python
import functools

def retry(times=3):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == times:
                        raise
        return wrapper
    return decorator

calls = {"n": 0}

@retry(times=3)
def flaky():
    calls["n"] += 1
    if calls["n"] < 3:
        raise ValueError("fail")
    return "ok"

assert flaky() == "ok" and calls["n"] == 3
```

### 40. Generator aur `yield`
Generator values ek-ek karke deta hai, poori list memory me nahi rakhta. Badi log file ya bade test data ke liye useful.
```python
def read_in_chunks(data, size):
    for i in range(0, len(data), size):
        yield data[i:i + size]

assert list(read_in_chunks([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
```

### 41. Exception handling + custom exception
```python
class ElementNotFoundError(Exception):
    pass

def find(items, x):
    if x not in items:
        raise ElementNotFoundError(f"{x} not found")
    return items.index(x)

try:
    find([1, 2], 5)
except ElementNotFoundError as e:
    msg = str(e)
else:
    msg = "no error"
finally:
    cleanup_done = True

assert msg == "5 not found" and cleanup_done
```
`else` tab chalta hai jab exception na aaye; `finally` hamesha chalta hai (driver.quit() jaisi cleanup ke liye).

### 42. Context manager (`with`)
`with` block ke end me resource apne aap band ho jata hai, error aaye tab bhi.
```python
from contextlib import contextmanager

log = []

@contextmanager
def browser_session():
    log.append("open")
    try:
        yield "driver"
    finally:
        log.append("quit")

with browser_session() as d:
    assert d == "driver"
assert log == ["open", "quit"]
```

### 43. OOP: class, inheritance, `super()` (Page Object Model ka base)
```python
class BasePage:
    def __init__(self, driver):
        self.driver = driver
    def title(self):
        return f"{self.driver}-title"

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "/login"

p = LoginPage("chrome")
assert p.title() == "chrome-title" and p.url == "/login"
```
Interview me POM samjhao: har page ki ek class, locators + actions usme, tests sirf page methods call karte hain.

### 44. `@staticmethod` vs `@classmethod` vs instance method
```python
class Config:
    env = "qa"
    def instance_m(self): return self.env          # object chahiye
    @classmethod
    def class_m(cls): return cls.env               # class pe kaam
    @staticmethod
    def static_m(x): return x * 2                  # na self, na cls

assert Config().instance_m() == "qa"
assert Config.class_m() == "qa"
assert Config.static_m(4) == 8
```

### 45. GIL kya hai? Threading vs multiprocessing
**GIL (Global Interpreter Lock)** CPython me ek time pe ek hi thread ko Python bytecode chalane deta hai. Isliye:
- **I/O-bound** kaam (API calls, browser waits) → `threading` ya `asyncio` theek hai, kyunki I/O wait ke dauran GIL chhoot jata hai.
- **CPU-bound** kaam (heavy calculation) → `multiprocessing` use karo.
- Tests parallel chalane ke liye pytest me `pytest-xdist` (`pytest -n 4`) alag processes use karta hai.

### 46. JSON aur CSV file padhna (test data ke liye)
```python
import json, csv, io

data = json.loads('{"user": "rk", "roles": ["qa"]}')
assert data["roles"][0] == "qa"
text = json.dumps(data)                  # dict -> JSON string

f = io.StringIO("username,password\nrk,123\nab,456\n")
rows = list(csv.DictReader(f))
assert rows[1]["username"] == "ab"
# Real file: with open("data.csv") as f: rows = list(csv.DictReader(f))
```

### 47. pytest fixture kya hai?
Fixture test se pehle setup aur baad me teardown karta hai. `yield` se pehle setup, baad me cleanup.
```python
import pytest

@pytest.fixture
def driver():
    d = {"browser": "chrome"}   # real me: webdriver.Chrome()
    yield d
    d.clear()                   # real me: d.quit()

def test_browser(driver):
    assert driver["browser"] == "chrome"
```
`scope="session"` dene pe poore run me ek hi baar banta hai. Shared fixtures `conftest.py` me rakhte hain.

### 48. pytest parametrize (data-driven testing)
```python
import pytest

@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),
    (-1, 1, 0),
    (0, 0, 0),
])
def test_add(a, b, expected):
    assert a + b == expected
```
Ek test function, teen alag test cases. Markers: `@pytest.mark.skip`, `@pytest.mark.xfail`, custom `@pytest.mark.smoke` aur `pytest -m smoke`.

### 49. `requests` se API test likho
```python
import requests

def test_get_user():
    resp = requests.get("https://reqres.in/api/users/2", timeout=10)
    assert resp.status_code == 200
    body = resp.json()
    assert body["data"]["id"] == 2
    assert "email" in body["data"]

def test_create_user():
    payload = {"name": "rk", "job": "sdet"}
    resp = requests.post("https://reqres.in/api/users", json=payload, timeout=10)
    assert resp.status_code == 201
    assert resp.json()["name"] == "rk"
```
Interview me bolna: status code, response body, schema, headers aur response time, sab validate karte hain. Negative cases bhi (galat token pe 401, missing field pe 400).

### 50. Selenium (Python) explicit wait
```python
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def login(driver, user, pwd):
    wait = WebDriverWait(driver, 10)
    wait.until(EC.visibility_of_element_located((By.ID, "username"))).send_keys(user)
    driver.find_element(By.ID, "password").send_keys(pwd)
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type=submit]"))).click()
```
- **Implicit wait:** har `find_element` pe global wait. **Explicit wait:** ek condition ke liye. Dono mix mat karo.
- `time.sleep()` se flaky tests bante hain; explicit wait use karo.
- Selenium 4.6+ me Selenium Manager driver khud download kar leta hai, `webdriver_manager` ki zaroorat nahi.

---

## Bonus: Iske alawa jo almost har jagah poocha gaya (2025-26)

- **SQL:** second highest salary, "employees earning more than their manager" (self join), `GROUP BY ... HAVING`, duplicate rows dhoondna.
- **Testing concepts:** smoke vs sanity vs regression, severity vs priority, bug life cycle, STLC, boundary value analysis aur equivalence partitioning.
- **Scenario:** "Login page / WhatsApp chat / lift / pen ke test cases likho". Functional, negative, UI, performance aur security cases alag-alag bolo.
- **API:** HTTP methods (GET/POST/PUT/PATCH/DELETE), status codes (200, 201, 204, 400, 401, 403, 404, 500), PUT vs PATCH, idempotency.
- **Framework:** apne project ka framework diagram bana ke samjhao: POM, config, test data, reporting (Allure), CI (Jenkins/GitHub Actions), flaky tests kaise handle kiye.
- **Naya trend (2026):** AI-based testing aur agentic AI projects pe sawal aane lage hain (Nykaa round 3 me project pe deep dive hua).

## Preparation plan (4 hafte)

| Hafta | Kya karein |
|---|---|
| 1 | Q1-15 (strings + arrays) khud likh ke practice, LeetCode Easy tag |
| 2 | Q16-30 + SQL ke 10 queries |
| 3 | Python Q31-50 + ek chhota pytest + requests + Selenium project GitHub pe |
| 4 | Mock interviews, apna framework explain karne ki practice, scenario-based test cases |

## Sources
- [Nykaa SDET interview experience, Nov 2026 (LeetCode Discuss)](https://leetcode.com/discuss/post/8604928/nykaa-interview-experience-sdet-qa-autom-r1xh/)
- [PhonePe SDET, Jun 2025 (Taro)](https://www.jointaro.com/interviews/companies/phonepe/experiences/software-development-engineer-in-test-sdet-pune-june-1-2025-accepted-offer-positive-c378a04f)
- [Coditas Associate SDET, Oct 2025 (Taro)](https://www.jointaro.com/interviews/companies/coditas/experiences/associate-sdet-india-october-1-2025-accepted-offer-positive-3f2df443/)
- [Swiggy SDET, Apr 2025 (Taro)](https://www.jointaro.com/interviews/companies/swiggy/experiences/software-development-engineer-in-test-sdet-india-april-1-2025-declined-offer-positive-1241e3fe)
- [BrowserStack SDET, Oct 2025 (Taro)](https://www.jointaro.com/interviews/companies/browserstack/experiences/software-development-engineer-in-test-sdet-mumbai-maharashtra-october-12-2025-no-offer-negative-b48654fb/)
