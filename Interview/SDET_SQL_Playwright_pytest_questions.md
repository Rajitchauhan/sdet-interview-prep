# SDET Interview: SQL + Playwright + pytest (most asked questions)

*21 Dec 2026. 0-2 saal experience ke liye. SQL queries sample tables pe chala ke check ki hain; pytest examples bhi run kiye hain.*

**Kitna poocha jata hai:** SQL lagbhag har SDET interview me 1-2 queries (Nykaa 2026 aur Coditas 2025 me bhi aaya). Playwright ab Selenium ke saath bahut poocha jata hai, khaas kar startups aur product companies me. pytest Python wale har role me.

---

## Part A: SQL (20 questions)

Saari queries in do tables pe hain:

```sql
CREATE TABLE departments (id INT PRIMARY KEY, name VARCHAR(50));
CREATE TABLE employees (
  id INT PRIMARY KEY, name VARCHAR(50), salary INT,
  dept_id INT, manager_id INT, joining_date DATE, email VARCHAR(100)
);
-- departments: (1,'QA'), (2,'Dev'), (3,'HR'), (4,'Sales')
-- employees:
-- (1,'Amit',90000,2,NULL,'2020-01-10','amit@x.com')
-- (2,'Neha',60000,1,1,'2021-03-15','neha@x.com')
-- (3,'Ravi',60000,1,1,'2022-07-01','ravi@x.com')
-- (4,'Sara',75000,2,1,'2023-02-20','sara@x.com')
-- (5,'Karan',45000,3,2,'2024-05-05','neha@x.com')   <- duplicate email
-- (6,'Pooja',95000,2,4,'2024-11-11',NULL)
```

### 1. Second highest salary
```sql
SELECT MAX(salary) AS second_highest
FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);
-- Result: 90000
```
Alternate: `SELECT DISTINCT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 1;`

### 2. N-th highest salary (jaise 3rd)
```sql
SELECT DISTINCT salary FROM employees
ORDER BY salary DESC
LIMIT 1 OFFSET 2;
-- Result: 75000   (OFFSET = N-1)
```

### 3. N-th highest with DENSE_RANK (duplicates handle karta hai)
```sql
SELECT DISTINCT salary FROM (
  SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
  FROM employees
) t
WHERE rnk = 4;
-- Result: 60000
```
**RANK vs DENSE_RANK vs ROW_NUMBER** (bahut poocha jata hai): salaries 100, 90, 90, 80 pe
ROW_NUMBER = 1,2,3,4 · RANK = 1,2,2,4 (gap) · DENSE_RANK = 1,2,2,3 (no gap).

### 4. Employees who earn more than their manager [Nykaa 2026]
```sql
SELECT e.name
FROM employees e
JOIN employees m ON e.manager_id = m.id
WHERE e.salary > m.salary;
-- Result: Pooja   (95000 > Sara 75000)
```
Ye **self join** hai: ek hi table ko do naam (alias) de ke khud se join.

### 5. Duplicate emails dhoondo
```sql
SELECT email, COUNT(*) AS cnt
FROM employees
WHERE email IS NOT NULL
GROUP BY email
HAVING COUNT(*) > 1;
-- Result: neha@x.com | 2
```

### 6. Duplicate rows delete karo (sabse chhoti id rakho)
```sql
DELETE FROM employees
WHERE email IS NOT NULL
  AND id NOT IN (
    SELECT MIN(id) FROM employees WHERE email IS NOT NULL GROUP BY email
  );
-- id 5 delete hoga
```
(MySQL me same table ka subquery direct allowed nahi hota; wahan subquery ko ek aur `SELECT * FROM (...) t` me wrap karte hain.)

### 7. Har department ki highest salary
```sql
SELECT d.name, MAX(e.salary) AS max_salary
FROM employees e
JOIN departments d ON e.dept_id = d.id
GROUP BY d.name;
-- Dev 95000, HR 45000, QA 60000
```

### 8. Har department ka highest paid employee (naam ke saath)
```sql
SELECT name, dept_id, salary FROM (
  SELECT name, dept_id, salary,
         RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rnk
  FROM employees
) t
WHERE rnk = 1;
-- Pooja (Dev), Neha + Ravi (QA, tie), Karan (HR)
```

### 9. Department wise employee count, sirf jahan 2 se zyada
```sql
SELECT dept_id, COUNT(*) AS cnt
FROM employees
GROUP BY dept_id
HAVING COUNT(*) > 2;
-- dept 2 | 3
```
**WHERE vs HAVING:** WHERE grouping se pehle rows filter karta hai, HAVING grouping ke baad groups filter karta hai.

### 10. Department jisme koi employee nahi
```sql
SELECT d.name
FROM departments d
LEFT JOIN employees e ON e.dept_id = d.id
WHERE e.id IS NULL;
-- Result: Sales
```

### 11. Joins ka difference (theory)
- **INNER JOIN:** sirf matching rows.
- **LEFT JOIN:** left table ki saari rows, right se match na ho to NULL.
- **RIGHT JOIN:** ulta.
- **FULL OUTER JOIN:** dono ki saari rows (MySQL me nahi hota; LEFT + RIGHT ko UNION karte hain).
- **SELF JOIN:** table khud se (Q4).
- **CROSS JOIN:** har row x har row.

### 12. Average se zyada salary wale employees
```sql
SELECT name, salary FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);
-- avg 70833 -> Amit, Sara, Pooja
```

### 13. Naam 'S' se shuru ya 'a' pe khatam
```sql
SELECT name FROM employees WHERE name LIKE 'S%';   -- Sara
SELECT name FROM employees WHERE name LIKE '%a';   -- Neha, Sara, Pooja
```
`%` = kitne bhi characters, `_` = exactly ek character.

### 14. NULL email wale employees
```sql
SELECT name FROM employees WHERE email IS NULL;   -- Pooja
```
`= NULL` kabhi kaam nahi karta, hamesha `IS NULL` / `IS NOT NULL`.

### 15. Employee aur uske manager ka naam (manager na ho to bhi)
```sql
SELECT e.name AS employee, m.name AS manager
FROM employees e
LEFT JOIN employees m ON e.manager_id = m.id;
-- Amit | NULL, Neha | Amit, ...
```

### 16. Top 3 salaries
```sql
SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 3;
-- Pooja, Amit, Sara
```
(SQL Server me `SELECT TOP 3 ...`.)

### 17. 2023 ke baad join karne wale
```sql
SELECT name FROM employees WHERE joining_date >= '2023-01-01';
-- Sara, Karan, Pooja
```

### 18. Salary ke hisaab se category (CASE)
```sql
SELECT name,
       CASE WHEN salary >= 90000 THEN 'High'
            WHEN salary >= 60000 THEN 'Mid'
            ELSE 'Low' END AS band
FROM employees;
```

### 19. DELETE vs TRUNCATE vs DROP (theory)
- **DELETE:** rows hatata hai, WHERE laga sakte ho, rollback ho sakta hai.
- **TRUNCATE:** saari rows ek saath, WHERE nahi, fast, table structure bachta hai.
- **DROP:** poori table (structure + data) khatam.

### 20. Testing me SQL kahan use hota hai? (interview me zaroor bolo)
- UI/API se data create karke DB me verify karna (jaise order place kiya to `orders` table me row aayi ya nahi).
- Test data setup aur cleanup.
- Data migration testing: source aur target table ka count aur values match karna.
- Constraints check: primary key, unique, NOT NULL, foreign key.

---

## Part B: Playwright (Python) (15 questions)

### 21. Playwright kya hai, Selenium se kaise alag?
| | Playwright | Selenium |
|---|---|---|
| Waits | **Auto-wait** built-in (element visible, enabled, stable hone tak rukta hai) | Explicit/implicit wait khud likhna padta hai |
| Browsers | Chromium, Firefox, WebKit (Safari engine) | Chrome, Firefox, Edge, Safari |
| Speed | Fast (browser se direct protocol) | WebDriver protocol, thoda slow |
| Built-in | Network mocking, tracing, video, codegen, API testing, multiple tabs/contexts | Zyada tar plugins se |
| Languages | JS/TS, Python, Java, .NET | Java, Python, C#, JS, Ruby |

### 22. Setup kaise karein?
```bash
pip install pytest-playwright
playwright install            # browsers download
pytest --headed --browser chromium
```

### 23. Pehla test (pytest-playwright ka `page` fixture)
```python
import re
from playwright.sync_api import Page, expect

def test_title(page: Page):
    page.goto("https://playwright.dev/")
    expect(page).to_have_title(re.compile("Playwright"))
    page.get_by_role("link", name="Get started").click()
    expect(page.get_by_role("heading", name="Installation")).to_be_visible()
```

### 24. Locators: kaunsa use karein?
Recommended order (Playwright docs ke hisaab se, user jaise dekhta hai waise):
1. `page.get_by_role("button", name="Login")`
2. `page.get_by_label("Email")`
3. `page.get_by_placeholder("Search")`
4. `page.get_by_text("Welcome")`
5. `page.get_by_test_id("submit-btn")` (`data-testid` attribute)
6. Last option: `page.locator("css=...")` ya `page.locator("xpath=...")`

Chaining aur filter:
```python
row = page.get_by_role("row").filter(has_text="Neha")
row.get_by_role("button", name="Edit").click()
```

### 25. Auto-waiting kya hai?
`click()`, `fill()` jaise actions se pehle Playwright khud check karta hai ki element attached, visible, stable, enabled hai aur events receive kar sakta hai. Isliye `time.sleep()` ki zaroorat nahi. `page.wait_for_timeout()` sirf debugging ke liye hai, tests me mat lagao.

### 26. `expect` assertions (auto-retry) vs normal `assert`
```python
expect(page.get_by_text("Saved")).to_be_visible()          # 5 sec tak retry karta hai
expect(page.locator("#count")).to_have_text("3")
expect(page).to_have_url(re.compile(".*/dashboard"))
```
Normal `assert page.locator("#count").text_content() == "3"` sirf ek baar check karta hai, isliye flaky ho sakta hai. Web assertions ke liye hamesha `expect`.

### 27. Browser, BrowserContext, Page ka difference
- **Browser:** ek launched browser (Chromium/Firefox/WebKit).
- **BrowserContext:** browser ke andar ek **alag incognito jaisa session** (alag cookies/storage). Har test ko naya context milta hai, isliye tests isolated rehte hain.
- **Page:** context ke andar ek tab.
Do users ek saath test karne hain (jaise chat app) to do contexts banao.

### 28. Login ek baar karke saare tests me reuse (storage state)
```python
# login karke state save
def save_login(page):
    page.goto("https://example.com/login")
    page.get_by_label("Username").fill("rk")
    page.get_by_label("Password").fill("secret")
    page.get_by_role("button", name="Login").click()
    page.context.storage_state(path="auth.json")

# conftest.py: har test ke context me wahi state load
import pytest

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "storage_state": "auth.json"}
```
Har test me login UI chalane se time bachta hai aur flakiness kam hoti hai.

### 29. Network mocking / API response intercept
```python
def test_mock_users(page):
    page.route("**/api/users", lambda route: route.fulfill(
        status=200, json=[{"id": 1, "name": "Mock User"}]
    ))
    page.goto("https://example.com/users")
    expect(page.get_by_text("Mock User")).to_be_visible()
```
Use: backend ready na ho, error states (500) test karne hon, ya slow third-party API hatana ho. Requests block bhi kar sakte ho: `page.route("**/*.png", lambda r: r.abort())`.

### 30. Playwright se API testing
```python
def test_api(playwright):
    ctx = playwright.request.new_context(base_url="https://reqres.in")
    resp = ctx.get("/api/users/2")
    assert resp.ok
    assert resp.json()["data"]["id"] == 2
    ctx.dispose()
```
Bahut companies UI test se pehle API se data bana leti hain, ye pooch sakte hain.

### 31. Naya tab / popup handle karna
```python
def test_new_tab(page):
    with page.context.expect_page() as new_page_info:
        page.get_by_role("link", name="Open in new tab").click()
    new_page = new_page_info.value
    new_page.wait_for_load_state()
    expect(new_page).to_have_title(re.compile("Docs"))
```

### 32. iframe, alert (dialog), file upload/download
```python
# iframe
page.frame_locator("#payment-frame").get_by_label("Card number").fill("4111111111111111")

# alert / confirm: handler pehle lagao, phir click
page.on("dialog", lambda dialog: dialog.accept())
page.get_by_role("button", name="Delete").click()

# upload
page.get_by_label("Upload").set_input_files("resume.pdf")

# download
with page.expect_download() as d:
    page.get_by_text("Download report").click()
d.value.save_as("report.pdf")
```

### 33. Screenshots, video, trace (debugging)
```bash
pytest --screenshot only-on-failure --video retain-on-failure --tracing retain-on-failure
playwright show-trace test-results/<test-folder>/trace.zip
```
**Trace Viewer** me har step ka DOM snapshot, network calls aur console logs dikhte hain. Flaky test debug karne ka sabse acha tareeka, interview me zaroor bolo.

### 34. Codegen kya hai?
`playwright codegen https://example.com` browser kholta hai, aap jo clicks karte ho uska code (locators ke saath) khud likhta hai. Locators dhoondne ke liye useful, lekin poora framework codegen se nahi banate.

### 35. Page Object Model in Playwright
```python
import re
from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username = page.get_by_label("Username")
        self.password = page.get_by_label("Password")
        self.submit = page.get_by_role("button", name="Login")

    def open(self):
        self.page.goto("/login")

    def login(self, user, pwd):
        self.username.fill(user)
        self.password.fill(pwd)
        self.submit.click()

def test_valid_login(page):
    lp = LoginPage(page)
    lp.open()
    lp.login("rk", "secret")
    expect(page).to_have_url(re.compile(".*/dashboard"))
```
`/login` jaisa relative URL `pytest --base-url https://example.com` (pytest-base-url plugin) se kaam karta hai.

---

## Part C: pytest (15 questions)

### 36. pytest test kaise dhoondhta hai?
Files `test_*.py` ya `*_test.py`, functions `test_*`, classes `Test*` (bina `__init__` ke). Command: `pytest -v`.

### 37. Fixture aur uska scope
```python
import pytest

@pytest.fixture(scope="module")
def db():
    conn = {"connected": True}   # setup
    yield conn
    conn["connected"] = False    # teardown

def test_db(db):
    assert db["connected"]
```
Scopes: `function` (default, har test), `class`, `module` (har file), `package`, `session` (poore run me ek baar).

### 38. `conftest.py` kya hai?
Shared fixtures aur hooks ki file. Usi folder aur subfolders ke tests me fixtures **bina import** ke mil jaate hain. Driver/browser setup, base URL, test data yahin rakhte hain.

### 39. Parametrize (data-driven)
```python
import pytest

@pytest.mark.parametrize("username, password, ok", [
    ("rk", "secret", True),
    ("rk", "wrong", False),
    ("", "", False),
], ids=["valid", "wrong-pass", "empty"])
def test_login(username, password, ok):
    assert (username == "rk" and password == "secret") == ok
```

### 40. Markers: smoke/regression alag chalana
```python
import pytest

@pytest.mark.smoke
def test_home():
    assert True

@pytest.mark.skip(reason="bug JIRA-123")
def test_broken():
    assert False

@pytest.mark.xfail(reason="known issue")
def test_known_fail():
    assert 1 == 2
```
`pytest.ini` me custom markers register karo:
```ini
[pytest]
markers =
    smoke: quick checks
    regression: full suite
```
Chalana: `pytest -m smoke`, `pytest -m "not regression"`.

### 41. Exception test karna
```python
import pytest

def divide(a, b):
    return a / b

def test_zero_division():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)
```

### 42. Parallel execution
`pip install pytest-xdist`, phir `pytest -n 4` (4 workers) ya `pytest -n auto`. Tests independent hone chahiye (shared data ya order pe depend na karein).

### 43. Failed tests dobara chalana (flaky)
- `pytest --lf` : sirf last run me fail hue tests.
- `pip install pytest-rerunfailures`, phir `pytest --reruns 2`.
Interview me bolna: rerun sirf temporary fix hai, asli kaam flaky hone ka reason (wait, test data, order dependency) dhoondna hai.

### 44. Reports
- HTML: `pip install pytest-html`, `pytest --html=report.html`
- Allure: `pip install allure-pytest`, `pytest --alluredir=allure-results`, phir `allure serve allure-results`
- CI ke liye JUnit XML: `pytest --junitxml=results.xml`

### 45. Useful command-line options
| Command | Kya karta hai |
|---|---|
| `pytest -v` | Har test ka naam aur result |
| `pytest -k "login and not admin"` | Naam se filter |
| `pytest -x` | Pehle fail pe ruk jao |
| `pytest -s` | `print` output dikhao |
| `pytest tests/test_login.py::test_valid` | Ek test chalao |
| `pytest --maxfail=3` | 3 fail ke baad ruko |

### 46. Fixture ko dusre fixture me use karna + `autouse`
```python
import pytest

@pytest.fixture
def user():
    return {"name": "rk"}

@pytest.fixture
def logged_in(user):
    return {**user, "token": "abc"}

@pytest.fixture(autouse=True)
def log_start():
    yield   # har test pe apne aap chalega

def test_token(logged_in):
    assert logged_in["token"] == "abc" and logged_in["name"] == "rk"
```

### 47. Fixture parametrize (har browser pe chalana)
```python
import pytest

@pytest.fixture(params=["chromium", "firefox"])
def browser_name_param(request):
    return request.param

def test_runs_on(browser_name_param):
    assert browser_name_param in ("chromium", "firefox")
```
Ye test 2 baar chalega. (pytest-playwright me iske liye seedha `--browser chromium --browser firefox`.)

### 48. Failure pe screenshot lene ka hook (conftest.py)
```python
import pytest

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            page.screenshot(path=f"screenshots/{item.name}.png")
```
(pytest-playwright me `--screenshot only-on-failure` ye khud kar deta hai, lekin ye hook Selenium me bhi kaam aata hai.)

### 49. Framework structure (har interview me "apna framework samjhao")
```
project/
├── pages/            # Page Objects (LoginPage, CartPage)
├── tests/            # test_login.py, test_cart.py
├── test_data/        # users.json, products.csv
├── utils/            # api_client.py, db_helper.py
├── conftest.py       # fixtures: browser, base_url, login state
├── pytest.ini        # markers, default options
├── requirements.txt
└── .github/workflows/tests.yml   # CI
```
Samjhane ka order: **kya test hota hai → kaise structure kiya → data kahan se aata hai → kaise chalta hai (CI) → report kahan milti hai → flaky tests kaise handle kiye.**

### 50. CI me tests kaise chalte hain? (GitHub Actions example)
```yaml
name: tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: playwright install --with-deps chromium
      - run: pytest -n auto --tracing retain-on-failure
      - uses: actions/upload-artifact@v4
        if: failure()
        with:
          name: traces
          path: test-results/
```

---

## Sources
- [Playwright Python: pytest plugin options aur fixtures (official docs)](https://playwright.dev/python/docs/test-runners)
- [Nykaa SDET interview experience, Nov 2026 (SQL round)](https://leetcode.com/discuss/post/8604928/nykaa-interview-experience-sdet-qa-autom-r1xh/)
- [Coditas Associate SDET, Oct 2025 (SQL salary query)](https://www.jointaro.com/interviews/companies/coditas/experiences/associate-sdet-india-october-1-2025-accepted-offer-positive-3f2df443/)
