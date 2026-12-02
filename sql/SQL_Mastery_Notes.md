<div align="center">

# 🧠 SQL Mastery Notes — SDET / QA Automation Interview Edition

![SQL](https://img.shields.io/badge/SQL-MySQL_8.0-4479A1?logo=mysql&logoColor=white)
![Level](https://img.shields.io/badge/Level-Beginner_to_Interview_Ready-success)
![Language](https://img.shields.io/badge/Explained_in-Hinglish-orange)
![Focus](https://img.shields.io/badge/Focus-SDET_%2F_QA_Automation-blueviolet)
![Lessons](https://img.shields.io/badge/Lessons-18-informational)
![Interview](https://img.shields.io/badge/Interview_Q%26A-included-red)

**Concept → Example → Output → Common Mistake → Practice → Interview Answer**

*Ye notes ek baar padho, aur life-time GitHub pe revise karte raho.* 🚀

</div>

---

## 🗺️ Roadmap (Table of Contents)

| # | Lesson | Level | Interview Weightage |
| :-: | --- | :-: | :-: |
| [L1](#l1) | Database & SQL ki Basics (terms, keys, NULL) | 🟢 Basic | ⭐⭐ |
| [L2](#l2) | SELECT, WHERE, ORDER BY, LIMIT, DISTINCT | 🟢 Basic | ⭐⭐⭐ |
| [L3](#l3) | Aggregate, GROUP BY, HAVING | 🟢 Basic | ⭐⭐⭐⭐⭐ |
| [L4](#l4) | SQL Execution Order (sabse important mental model) | 🟡 Core | ⭐⭐⭐⭐⭐ |
| [L5](#l5) | JOINs — INNER, LEFT, RIGHT, FULL, CROSS + `ON` vs `WHERE` | 🟡 Core | ⭐⭐⭐⭐⭐ |
| [L6](#l6) | Self Join (hierarchy, pairs, mirror duplicates) | 🟡 Core | ⭐⭐⭐⭐ |
| [L7](#l7) | Subquery, EXISTS, NOT EXISTS & Anti-Join | 🟠 Important | ⭐⭐⭐⭐⭐ |
| [L8](#l8) | CASE, NULL functions, UNION, Useful functions | 🟡 Core | ⭐⭐⭐⭐ |
| [L9](#l9) | CTE (`WITH`) & Recursive CTE | 🟠 Important | ⭐⭐⭐⭐ |
| [L10](#l10) | Window Functions I — `OVER`, `PARTITION BY`, ROW_NUMBER / RANK / DENSE_RANK | 🔴 Advanced | ⭐⭐⭐⭐⭐ |
| [L11](#l11) | Window Functions II — LAG / LEAD, running total, frames, NTILE | 🔴 Advanced | ⭐⭐⭐⭐⭐ |
| [L12](#l12) | INSERT / UPDATE / DELETE, Transactions & Safe QA Practice | 🟡 Core | ⭐⭐⭐⭐ |
| [L13](#l13) | DDL, Constraints & Normalization | 🟡 Core | ⭐⭐⭐ |
| [L14](#l14) | Indexes & Query Performance | 🔴 Advanced | ⭐⭐⭐⭐ |
| [L15](#l15) | SQL for SDET — DB Validation + Python/pytest | 🟣 SDET Special | ⭐⭐⭐⭐⭐ |
| [L16](#l16) | 🎤 Interview Q&A + Coding Problems (with hidden solutions) | 🟣 Interview | ⭐⭐⭐⭐⭐ |
| [L17](#l17) | 🧠 Confusion Log (meri galtiyan → sahi reasoning) | 🟣 Revision | ⭐⭐⭐⭐ |
| [L18](#l18) | 📋 One-Page Cheat Sheet | 🟣 Revision | ⭐⭐⭐⭐⭐ |
| [Appendix](#appendix) | Setup script, Progress Tracker, Practice Plan | 🛠️ | — |

---

## 🎨 Legend — Colors ka matlab

| Symbol | Matlab |
| :-: | --- |
| 🟢 / ✅ | Sahi tarika / Best practice |
| 🔴 / ❌ | Galat tarika / Common mistake |
| 🟡 / ⚠️ | Dhyan se — trap ho sakta hai |
| 🔵 | Concept / Theory |
| 🟣 | Interview point |
| 🟠 | Practice / Exercise |
| 🏭 | Real-world (QA/SDET project mein kaise use hota hai) |
| 🧪 | Try karo (khud run karke dekho) |

GitHub ke coloured **alert boxes** jo is file mein milenge:

> [!NOTE]
> 🔵 **NOTE** — extra concept ya yaad rakhne wali baat.

> [!TIP]
> 🟢 **TIP** — shortcut ya best practice.

> [!IMPORTANT]
> 🟣 **IMPORTANT** — interview mein zaroor poochha jaata hai.

> [!WARNING]
> 🟡 **WARNING** — yahan galti hoti hai.

> [!CAUTION]
> 🔴 **CAUTION** — production/data ke liye khatarnak.

---

## 📖 Ye notes kaise use karein?

1. **Pehle ek baar L1 → L18 order mein padho.** Har lesson ka format same hai: **WHY → WHAT → HOW → CODE → Output → Line-by-line → Real-world → Mistakes → Practice → Review.**
2. **Har query khud MySQL mein run karo.** Setup script [Appendix](#appendix) mein hai — copy-paste karke tables ban jaayenge.
3. **Practice solutions `<details>` ke andar chhupe hain** — pehle khud likho, phir click karke dekho. 👇

<details>
<summary>🖱️ <b>Demo: Click karke dekho (ye interactive hai!)</b></summary>

Aise hi har practice question ka solution chhupa hoga. **Pehle khud try karo, phir kholo.** Cheating = zero learning. 😄

</details>

4. **Interview se 2 din pehle:** sirf [L17 Confusion Log](#l17) + [L18 Cheat Sheet](#l18) + [L16 Q&A](#l16) revise karo.

> [!NOTE]
> **Dialect:** Saare examples **MySQL 8.0+** ke hisaab se hain (kyunki Window Functions aur CTE MySQL 8 se aaye). Jahan PostgreSQL / SQL Server / Oracle mein farak hai, wahan alag se bataya gaya hai.
> Saare **Output tables real run karke nikaale gaye hain** — apne system pe same aayenge (jab tak setup script same use karo).

---

## 🗄️ Sample Database (poori notes mein yehi use hoga)

Ek chhoti QA-company ka database. **Ek baar in tables ko dhyan se dekh lo — baad mein har example inhi pe chalega.**

```mermaid
erDiagram
    DEPARTMENTS ||--o{ EMPLOYEES : "has"
    EMPLOYEES ||--o{ EMPLOYEES : "manages (self reference)"
    TEST_CASES ||--o{ TEST_EXECUTIONS : "is run as"
    EMPLOYEES ||--o{ SALES : "makes"
    CUSTOMERS ||--o{ ORDERS : "places"

    DEPARTMENTS {
        int department_id PK
        string department_name
    }
    EMPLOYEES {
        int emp_id PK
        string emp_name
        int department_id FK
        int manager_id FK
        int salary
    }
    TEST_CASES {
        int test_case_id PK
        string test_case_name
        string module
    }
    TEST_EXECUTIONS {
        int execution_id PK
        int test_case_id
        string status
        int duration_sec
        datetime executed_at
        int defect_id
    }
    SALES {
        int employee_id
        date month_start
        int sales
    }
    CUSTOMERS {
        int customer_id PK
        string customer_name
    }
    ORDERS {
        int order_id PK
        int customer_id
        date order_date
        int amount
    }
```

### 📋 `departments`
| department_id | department_name |
| --- | --- |
| 10 | Management |
| 20 | IT |
| 30 | QA |
| 40 | HR |

### 👥 `employees`  *(`manager_id` → isi table ke `emp_id` ko point karta hai — Rohan CEO hai, uska manager NULL hai)*
| emp_id | emp_name | department_id | manager_id | salary |
| --- | --- | --- | --- | --- |
| 1 | Rohan | 10 | NULL | 150000 |
| 2 | Amit | 20 | 1 | 90000 |
| 3 | Priya | 30 | 1 | 60000 |
| 4 | Neha | 20 | 2 | 95000 |
| 5 | Karan | 20 | 2 | 70000 |
| 6 | Sneha | 30 | 3 | 70000 |
| 7 | Vikas | 30 | 3 | 55000 |
| 8 | Isha | 30 | 3 | 55000 |

### 🧪 `test_cases`
| test_case_id | test_case_name | module |
| --- | --- | --- |
| 101 | Login Test | Auth |
| 102 | Logout Test | Auth |
| 103 | Payment Test | Billing |
| 104 | Invoice Test | Billing |
| 105 | Cart Test | Cart |
| 106 | Profile Test | Profile |

### ▶️ `test_executions`
| execution_id | test_case_id | status | duration_sec | executed_at | defect_id |
| --- | --- | --- | --- | --- | --- |
| 1 | 101 | PASS | 12 | 2026-11-01 10:00:00 | NULL |
| 2 | 101 | FAIL | 15 | 2026-11-01 11:00:00 | 5001 |
| 3 | 101 | PASS | 10 | 2026-11-01 12:00:00 | NULL |
| 4 | 102 | PASS | 8 | 2026-11-01 10:30:00 | NULL |
| 5 | 103 | FAIL | 20 | 2026-11-01 11:30:00 | NULL |
| 6 | 103 | PASS | 18 | 2026-11-01 14:00:00 | NULL |
| 7 | 104 | FAIL | 25 | 2026-11-01 12:30:00 | 5002 |
| 8 | 999 | PASS | 5 | 2026-11-01 13:00:00 | NULL |

> [!WARNING]
> 🟡 **Dhyan do (jaan-boojhkar rakha gaya hai):**
> - `105` (Cart Test) aur `106` (Profile Test) ka **koi execution nahi hai** → Anti-Join practice ke liye.
> - `test_executions` mein `test_case_id = 999` hai jo `test_cases` mein **exist hi nahi karta** → ye **orphan record** hai (data-quality bug jo QA ko pakadna hota hai).
> - `execution_id = 5` **FAIL** hua lekin uska `defect_id` **NULL** hai → "failed test without defect" wala scenario.

### 🛒 Baaki practice tables

<table>
<tr>
<td valign="top">

**`test_team`**
| emp_id | emp_name | module |
| --- | --- | --- |
| 1 | Amit | Billing |
| 2 | Priya | Billing |
| 3 | Rahul | Auth |

</td>
<td valign="top">

**`sales`**
| employee_id | month_start | sales |
| --- | --- | --- |
| 1 | 2026-01-01 | 1000 |
| 1 | 2026-02-01 | 1500 |
| 1 | 2026-03-01 | 1200 |
| 1 | 2026-04-01 | 1800 |
| 2 | 2026-01-01 | 800 |
| 2 | 2026-02-01 | 900 |
| 2 | 2026-03-01 | 700 |

</td>
</tr>
<tr>
<td valign="top">

**`customers`**
| customer_id | customer_name |
| --- | --- |
| 201 | Asha |
| 202 | Bilal |
| 203 | Chitra |
| 204 | Dev |

</td>
<td valign="top">

**`orders`**
| order_id | customer_id | order_date | amount |
| --- | --- | --- | --- |
| 1 | 201 | 2026-01-05 | 500 |
| 2 | 202 | 2026-01-07 | 300 |
| 3 | 201 | 2026-02-10 | 700 |
| 4 | 203 | 2026-02-11 | 200 |
| 5 | 202 | 2026-03-01 | 450 |
| 6 | 201 | 2026-03-15 | 100 |

</td>
</tr>
<tr>
<td valign="top">

**`users`**
| user_id | email |
| --- | --- |
| 1 | a@x.com |
| 2 | b@x.com |
| 3 | a@x.com |
| 4 | c@x.com |
| 5 | b@x.com |
| 6 | a@x.com |

</td>
<td></td>
</tr>
</table>

---

<a id="l1"></a>
# 🟢 Lesson 1 — Database & SQL ki Basics

> [!NOTE]
> **Is lesson ke baad tum:** Table/Row/Column/Key/NULL ka matlab bata paoge, aur SQL ke 5 sub-languages (DQL, DML, DDL, DCL, TCL) ka farak samjhaoge.

## 🤔 WHY — SDET ko SQL kyun aati honi chahiye?

UI aur API sirf **upar ki parat** hain. Asli data **database** mein rehta hai. Ek SDET ko ye karna padta hai:

- 🏭 UI se order place kiya → **DB mein `orders` table mein row sach mein aayi?** (DB validation)
- 🏭 Test shuru hone se pehle **test data insert** karna, test ke baad **cleanup** karna
- 🏭 Bug aaya → **root cause** DB mein dhundna (duplicate row? NULL value? orphan record?)
- 🏭 Interview mein **SQL round** lagbhag har SDET interview mein hota hai

## 📖 WHAT — Terms (pehle define, phir use)

| Term | Matlab | Example (hamare DB se) |
| --- | --- | --- |
| **Database** | Tables ka collection | `qa_db` |
| **Table** | Rows + columns ka grid (Excel sheet jaisa) | `employees` |
| **Row** (record / tuple) | Ek single entry | Amit ki poori line |
| **Column** (field / attribute) | Ek type ki information | `salary` |
| **Primary Key (PK)** | Wo column jo **har row ko unique** pehchaane. **Unique + NOT NULL**. Ek table mein ek hi PK | `emp_id` |
| **Foreign Key (FK)** | Wo column jo **dusri table ke PK** ko point kare → relationship banata hai | `employees.department_id` → `departments.department_id` |
| **NULL** | "Value maloom nahi / hai hi nahi" (**0 nahi, empty string nahi**) | `Rohan.manager_id` |
| **Schema** | Table ka structure (columns + types + rules) | `CREATE TABLE ...` |

### Unique ID vs Category ID — (ye samajh gaye to GROUP BY / PARTITION BY kabhi galat nahi hoga)

| Type | Kya hai | Repeat hota hai? | Example | Isse GROUP/PARTITION? |
| --- | --- | :-: | --- | :-: |
| **Unique ID (PK)** | Har row ka apna serial number | ❌ Nahi | `execution_id`, `order_id`, `emp_id` | ❌ **Kabhi nahi** |
| **Category ID (FK)** | Bahut rows ek hi value share karti hain | ✅ Haan | `test_case_id`, `department_id`, `customer_id` | ✅ **Hamesha yahi** |

> [!IMPORTANT]
> 🟣 Ye table [L10](#l10) aur [L17](#l17) mein baar-baar kaam aayegi.

## ⚙️ HOW — SQL ke 5 hisse

| Sub-language | Full form | Kaam | Commands |
| --- | --- | --- | --- |
| **DQL** | Data Query Language | Data **padhna** | `SELECT` |
| **DML** | Data Manipulation Language | Data **badalna** | `INSERT`, `UPDATE`, `DELETE` |
| **DDL** | Data Definition Language | Structure **banana/badalna** | `CREATE`, `ALTER`, `DROP`, `TRUNCATE` |
| **DCL** | Data Control Language | **Permission** dena | `GRANT`, `REVOKE` |
| **TCL** | Transaction Control Language | Changes ko **save/undo** karna | `COMMIT`, `ROLLBACK`, `SAVEPOINT` |

```mermaid
flowchart LR
    A[SQL] --> B[DQL<br/>SELECT]
    A --> C[DML<br/>INSERT UPDATE DELETE]
    A --> D[DDL<br/>CREATE ALTER DROP TRUNCATE]
    A --> E[DCL<br/>GRANT REVOKE]
    A --> F[TCL<br/>COMMIT ROLLBACK]
    style B fill:#4ade80,color:#000
    style C fill:#facc15,color:#000
    style D fill:#fb923c,color:#000
    style E fill:#a78bfa,color:#000
    style F fill:#60a5fa,color:#000
```

## ⚠️ Common Mistakes

| ❌ Galat soch | ✅ Sahi soch |
| --- | --- |
| "NULL matlab 0" | NULL = **unknown**. `0` ek real number hai |
| "NULL matlab empty string `''`" | `''` ek real (khaali) string hai, NULL "kuch hai hi nahi" |
| "Primary key mein NULL chalega" | PK = Unique **+ NOT NULL** |
| "Ek table mein 2 primary key" | Ek hi PK (par wo **composite** — multiple columns ka — ho sakta hai) |

## 📌 Quick Review
- PK = unique pehchaan, FK = dusri table se link
- NULL ≠ 0 ≠ `''`
- SELECT = DQL; INSERT/UPDATE/DELETE = DML; CREATE/ALTER/DROP = DDL

---

<a id="l2"></a>
# 🟢 Lesson 2 — SELECT, WHERE, ORDER BY, LIMIT, DISTINCT

> [!NOTE]
> **Is lesson ke baad tum:** Kisi bhi table se filter + sort + limit karke data nikaal paoge, aur **NULL ka trap** (`= NULL` kyun kaam nahi karta) samjhaoge.

## 🤔 WHY
Data nikaalne ka sabse basic tool. Har advanced query (JOIN, window) inhi blocks pe bani hoti hai.

## 📖 WHAT — Building blocks

| Clause | Kaam |
| --- | --- |
| `SELECT` | Kaun se columns chahiye |
| `FROM` | Kis table se |
| `WHERE` | **Row filter** (kaun si rows chahiye) |
| `ORDER BY` | Sorting (`ASC` default, `DESC`) |
| `LIMIT n` | Sirf pehli `n` rows |
| `DISTINCT` | Duplicate rows hatao |
| `AS` | Alias (column/table ko chhota naam) |

| Operator | Matlab | Example |
| --- | --- | --- |
| `=`, `!=` / `<>`, `<`, `>`, `<=`, `>=` | Comparison | `salary >= 70000` |
| `AND`, `OR`, `NOT` | Logic | `status='FAIL' AND defect_id IS NULL` |
| `IN (...)` | List mein se koi ek | `module IN ('Auth','Billing')` |
| `BETWEEN a AND b` | Range (**dono end inclusive**) | `duration_sec BETWEEN 10 AND 18` |
| `LIKE` | Pattern: `%` = koi bhi characters, `_` = ek character | `LIKE 'P%'` |
| `IS NULL` / `IS NOT NULL` | NULL check | `defect_id IS NULL` |

## 💻 CODE + Output

**1️⃣ Sirf FAIL hue executions:**
```sql
SELECT execution_id, test_case_id, status, duration_sec
FROM test_executions
WHERE status = 'FAIL'
ORDER BY execution_id;
```

**📤 Output:**

| execution_id | test_case_id | status | duration_sec |
| --- | --- | --- | --- |
| 2 | 101 | FAIL | 15 |
| 5 | 103 | FAIL | 20 |
| 7 | 104 | FAIL | 25 |


**2️⃣ Pattern + list:**
```sql
SELECT test_case_id, test_case_name, module
FROM test_cases
WHERE test_case_name LIKE 'P%'
   OR module IN ('Auth')
ORDER BY test_case_id;
```

**📤 Output:**

| test_case_id | test_case_name | module |
| --- | --- | --- |
| 101 | Login Test | Auth |
| 102 | Logout Test | Auth |
| 103 | Payment Test | Billing |
| 106 | Profile Test | Profile |


**3️⃣ BETWEEN (dono end include hote hain):**
```sql
SELECT execution_id, duration_sec
FROM test_executions
WHERE duration_sec BETWEEN 10 AND 18
ORDER BY execution_id;
```

**📤 Output:**

| execution_id | duration_sec |
| --- | --- |
| 1 | 12 |
| 2 | 15 |
| 3 | 10 |
| 6 | 18 |


**4️⃣ Top 3 sabse slow runs:**
```sql
SELECT execution_id, test_case_id, duration_sec
FROM test_executions
ORDER BY duration_sec DESC
LIMIT 3;
```

**📤 Output:**

| execution_id | test_case_id | duration_sec |
| --- | --- | --- |
| 7 | 104 | 25 |
| 5 | 103 | 20 |
| 6 | 103 | 18 |


**5️⃣ DISTINCT + alias + calculation:**
```sql
SELECT DISTINCT status
FROM test_executions
ORDER BY status;
```

**📤 Output:**

| status |
| --- |
| FAIL |
| PASS |


```sql
SELECT emp_name AS name, salary * 12 AS annual_salary
FROM employees
WHERE department_id = 30
ORDER BY annual_salary DESC, emp_name;
```

**📤 Output:**

| name | annual_salary |
| --- | --- |
| Sneha | 840000 |
| Priya | 720000 |
| Isha | 660000 |
| Vikas | 660000 |


## 🔍 Line-by-line (query 4)
1. `SELECT execution_id, test_case_id, duration_sec` → sirf ye 3 columns chahiye
2. `FROM test_executions` → is table se
3. `ORDER BY duration_sec DESC` → sabse bada duration upar
4. `LIMIT 3` → sort hone ke **baad** pehli 3 rows

## 🚨 NULL ka Trap (interview favourite)

`NULL` ka matlab "unknown" hai. **Unknown = Unknown ka jawab bhi unknown** hota hai, TRUE nahi. Isliye:

```sql
SELECT execution_id, status, defect_id
FROM test_executions
WHERE defect_id = NULL;
```

**📤 Output:**

_(0 rows — kuch bhi return nahi hua)_


> 🔴 **0 rows!** `= NULL` kabhi TRUE nahi hota. NULL check ke liye **`IS NULL`** use karo:

```sql
SELECT execution_id, status, defect_id
FROM test_executions
WHERE status = 'FAIL' AND defect_id IS NULL;
```

**📤 Output:**

| execution_id | status | defect_id |
| --- | --- | --- |
| 5 | FAIL | NULL |


> 🏭 **QA ka real use:** "Jo test FAIL hue par unka bug (defect) log nahi hua" — ye exact query hai. Ye **traceability gap** hai.

### NULL ki 3-valued logic (TRUE / FALSE / UNKNOWN)

| Expression | Result |
| --- | :-: |
| `NULL = NULL` | **NULL** (unknown) |
| `NULL IS NULL` | **TRUE** |
| `5 + NULL` | **NULL** |
| `NULL AND FALSE` | **FALSE** |
| `NULL AND TRUE` | **NULL** |
| `NULL OR TRUE` | **TRUE** |
| `NULL OR FALSE` | **NULL** |

> [!TIP]
> `WHERE` sirf wahi rows rakhta hai jinka condition **TRUE** ho. FALSE **aur UNKNOWN dono** rows reject ho jaati hain.

## 🧾 Row limit ka syntax har DB mein alag

| DB | Syntax |
| --- | --- |
| MySQL / PostgreSQL / SQLite | `LIMIT 3` |
| SQL Server | `SELECT TOP 3 ...` |
| Oracle 12c+ / standard SQL | `FETCH FIRST 3 ROWS ONLY` |

## ⚠️ Common Mistakes
```diff
- WHERE defect_id = NULL          -- hamesha 0 rows
+ WHERE defect_id IS NULL

- WHERE status = FAIL             -- FAIL ko column samjhega
+ WHERE status = 'FAIL'           -- text ko single quotes chahiye

- ORDER BY ke bina LIMIT 1        -- "pehli row" ka koi guarantee nahi
+ ORDER BY duration_sec DESC LIMIT 1
```

## 🎯 Practice

**Q1.** `employees` se wo log nikaalo jinka **manager nahi hai**.
<details><summary>✅ Solution</summary>

```sql
SELECT emp_id, emp_name FROM employees WHERE manager_id IS NULL;
```

**📤 Output:**

| emp_id | emp_name |
| --- | --- |
| 1 | Rohan |

</details>

**Q2.** `test_executions` se **PASS** hue runs, jinka duration 10 sec se zyada ho, slowest pehle.
<details><summary>✅ Solution</summary>

```sql
SELECT execution_id, test_case_id, duration_sec
FROM test_executions
WHERE status = 'PASS' AND duration_sec > 10
ORDER BY duration_sec DESC;
```

**📤 Output:**

| execution_id | test_case_id | duration_sec |
| --- | --- | --- |
| 6 | 103 | 18 |
| 1 | 101 | 12 |

</details>

## 📌 Quick Review
- NULL ke liye **`IS NULL`**, kabhi `= NULL` nahi
- `BETWEEN` = inclusive
- `ORDER BY` ke bina `LIMIT` ka order guaranteed nahi

---

<a id="l3"></a>
# 🟢 Lesson 3 — Aggregate Functions, GROUP BY, HAVING

> [!NOTE]
> **Is lesson ke baad tum:** "Har department ki average salary", "har test ke fail count" jaise sawal solve kar paoge, aur `WHERE` vs `HAVING` ka farak bata paoge.

## 🤔 WHY
Business sawal aise hote hain: *"kitne tests fail hue?", "average duration kya hai?", "kis module mein sabse zyada bugs?"* — ye sab **summary** sawal hain. Summary ke liye aggregate chahiye.

## 📖 WHAT

**Aggregate function** = bahut saari rows ko **ek single value** mein badal deta hai.

| Function | Kaam | NULL ke saath |
| --- | --- | --- |
| `COUNT(*)` | Saari rows count | NULL wali rows bhi count |
| `COUNT(col)` | Us column ki **non-NULL** values count | NULL **skip** |
| `COUNT(DISTINCT col)` | Unique non-NULL values | NULL skip |
| `SUM(col)` | Jod | NULL skip |
| `AVG(col)` | Average | NULL skip (denominator mein bhi nahi!) |
| `MIN(col)` / `MAX(col)` | Chhota / bada | NULL skip |

**`GROUP BY`** = rows ko category ke hisaab se **dibbon (groups)** mein baant do, phir har dibbe pe aggregate chalao.

## ⚙️ HOW

```mermaid
flowchart LR
    A["8 rows<br/>test_executions"] --> B["GROUP BY status"]
    B --> C["📦 FAIL group<br/>3 rows"]
    B --> D["📦 PASS group<br/>5 rows"]
    C --> E["COUNT = 3"]
    D --> F["COUNT = 5"]
    style C fill:#f87171,color:#000
    style D fill:#4ade80,color:#000
```

## 💻 CODE + Output

**1️⃣ COUNT ke 3 roop — farak dekho:**
```sql
SELECT COUNT(*)                    AS total_rows,
       COUNT(defect_id)            AS rows_with_defect,
       COUNT(DISTINCT test_case_id) AS unique_tests
FROM test_executions;
```

**📤 Output:**

| total_rows | rows_with_defect | unique_tests |
| --- | --- | --- |
| 8 | 2 | 5 |


> 🔵 8 rows hain, par `defect_id` sirf 2 mein hai (baaki NULL) → `COUNT(defect_id)` = 2. 5 alag test_case_id hain: 101, 102, 103, 104, 999.

**2️⃣ Status-wise summary:**
```sql
SELECT status,
       COUNT(*)                      AS runs,
       ROUND(AVG(duration_sec), 2)   AS avg_duration
FROM test_executions
GROUP BY status
ORDER BY status;
```

**📤 Output:**

| status | runs | avg_duration |
| --- | --- | --- |
| FAIL | 3 | 20 |
| PASS | 5 | 10.6 |


**3️⃣ WHERE + GROUP BY + HAVING saath mein:**
```sql
SELECT department_id,
       COUNT(*)    AS emp_count,
       AVG(salary) AS avg_salary
FROM employees
WHERE salary > 50000
GROUP BY department_id
HAVING AVG(salary) > 70000
ORDER BY department_id;
```

**📤 Output:**

| department_id | emp_count | avg_salary |
| --- | --- | --- |
| 10 | 1 | 150000 |
| 20 | 3 | 85000 |


## 🔍 Line-by-line (query 3)
1. `FROM employees` → table load
2. `WHERE salary > 50000` → **pehle rows filter** (individual employee level)
3. `GROUP BY department_id` → bachi hui rows ko department ke dibbon mein baanto
4. `AVG(salary)` → har dibbe ki average
5. `HAVING AVG(salary) > 70000` → **ab dibbon ko filter** karo (QA dept ki avg 60000 thi → bahar)

### 🆚 WHERE vs HAVING

| | `WHERE` | `HAVING` |
| --- | --- | --- |
| Kab chalta hai | Grouping se **pehle** | Grouping ke **baad** |
| Kisko filter karta hai | **Rows** | **Groups** |
| Aggregate use kar sakte? | ❌ **Nahi** | ✅ Haan |
| Example | `WHERE salary > 50000` | `HAVING AVG(salary) > 70000` |

> [!IMPORTANT]
> 🟣 **Golden Rule (tumhare notes se):** `SELECT` list mein **normal column aur aggregate function saath nahi aa sakte**, jab tak:
> 1. us normal column ko **`GROUP BY`** mein na daalo, **ya**
> 2. aggregate ke aage **`OVER()`** (window function) na lagao → [L10](#l10)

### 🧠 GROUP BY rows ko *sikod* deta hai
`GROUP BY department_id` karte hi 8 employees ki 8 rows → sirf **3 summary rows** bachti hain. Ab tum **kisi ek employee ka naam ya uski salary nahi dekh sakte** (wo individual detail khatam). Agar summary **ke saath-saath** individual rows bhi chahiye → **Window Function** ([L10](#l10)).

## 🏭 Real-world (QA)

```sql
-- Module-wise execution summary (daily test report ka base)
SELECT tc.module,
       COUNT(*)                                        AS total_runs,
       SUM(CASE WHEN te.status = 'FAIL' THEN 1 ELSE 0 END) AS failed_runs
FROM test_executions te
JOIN test_cases tc ON tc.test_case_id = te.test_case_id
GROUP BY tc.module
ORDER BY tc.module;
```

**📤 Output:**

| module | total_runs | failed_runs |
| --- | --- | --- |
| Auth | 4 | 1 |
| Billing | 3 | 2 |


> (`JOIN` aur `CASE` aage L5 aur L8 mein detail se aayenge — abhi bas result dekho.)

## ⚠️ Common Mistakes

```diff
- SELECT department_id, emp_name, AVG(salary)
- FROM employees GROUP BY department_id;
-- ❌ ERROR 1055: ... nonaggregated column 'emp_name' ... incompatible with sql_mode=only_full_group_by
+ SELECT department_id, AVG(salary) FROM employees GROUP BY department_id;

- WHERE AVG(salary) > 70000        -- ❌ aggregate WHERE mein allowed nahi
+ HAVING AVG(salary) > 70000       -- ✅

- COUNT(defect_id)   -- jab total rows chahiye the
+ COUNT(*)           -- NULL wali rows bhi gino
```

## 🎯 Practice

**Q1.** Har `test_case_id` ke kitne executions hue? (zyada se kam)
<details><summary>✅ Solution</summary>

```sql
SELECT test_case_id, COUNT(*) AS run_count
FROM test_executions
GROUP BY test_case_id
ORDER BY run_count DESC, test_case_id;
```

**📤 Output:**

| test_case_id | run_count |
| --- | --- |
| 101 | 3 |
| 103 | 2 |
| 102 | 1 |
| 104 | 1 |
| 999 | 1 |

</details>

**Q2.** Wo test_case_id nikaalo jo **1 se zyada baar** run hue.
<details><summary>✅ Solution</summary>

```sql
SELECT test_case_id, COUNT(*) AS run_count
FROM test_executions
GROUP BY test_case_id
HAVING COUNT(*) > 1
ORDER BY test_case_id;
```

**📤 Output:**

| test_case_id | run_count |
| --- | --- |
| 101 | 3 |
| 103 | 2 |

</details>

## 📌 Quick Review
- `COUNT(*)` NULL gino, `COUNT(col)` NULL skip
- Row filter → `WHERE`; Group filter → `HAVING`
- GROUP BY rows sikodta hai; window nahi

---

<a id="l4"></a>
# 🟡 Lesson 4 — SQL Execution Order (Sabse Important Mental Model)

> [!NOTE]
> **Is lesson ke baad tum:** samjhoge ki "alias WHERE mein kyun nahi chalta", "window function WHERE mein kyun nahi", "CTE kyun chahiye" — **teeno ka ek hi jawab hai.**

## 🤔 WHY
Hum query **likhte** ek order mein hain, par SQL usse **chalata** doosre order mein hai. Jo is order ko jaanta hai, wo aadhi errors bina googling ke samajh leta hai.

## 📖 WHAT — Likhne ka order vs Chalne ka order

```mermaid
flowchart LR
    A["1️⃣ FROM<br/>+ JOIN"] --> B["2️⃣ WHERE"]
    B --> C["3️⃣ GROUP BY"]
    C --> D["4️⃣ HAVING"]
    D --> E["5️⃣ SELECT<br/>+ Window Functions"]
    E --> F["6️⃣ DISTINCT"]
    F --> G["7️⃣ ORDER BY"]
    G --> H["8️⃣ LIMIT"]
    style A fill:#60a5fa,color:#000
    style B fill:#4ade80,color:#000
    style C fill:#facc15,color:#000
    style D fill:#fb923c,color:#000
    style E fill:#f472b6,color:#000
    style F fill:#a78bfa,color:#000
    style G fill:#2dd4bf,color:#000
    style H fill:#f87171,color:#000
```

| Step | Clause | Ye step kya karta hai |
| :-: | --- | --- |
| 1 | `FROM` / `JOIN` | Tables load + jodna |
| 2 | `WHERE` | Individual rows filter |
| 3 | `GROUP BY` | Groups banana |
| 4 | `HAVING` | Groups filter |
| 5 | `SELECT` + **Window functions** | Columns/expressions calculate; **yahin `rn`, `rank` bante hain**; alias yahin ban-ta hai |
| 6 | `DISTINCT` | Duplicate hatana |
| 7 | `ORDER BY` | Sorting |
| 8 | `LIMIT` | Rows kaatna |

## 💻 CODE — Har step number ke saath

```sql
SELECT department_id, AVG(salary) AS avg_sal      -- step 5
FROM employees                                    -- step 1
WHERE salary > 50000                              -- step 2
GROUP BY department_id                            -- step 3
HAVING AVG(salary) > 70000                        -- step 4
ORDER BY avg_sal DESC                             -- step 7 (alias yahan chalta hai)
LIMIT 1;                                          -- step 8
```

**📤 Output:**

| department_id | avg_sal |
| --- | --- |
| 10 | 150000 |


## 🧠 Is order se 3 bade sawaalon ke jawab

### ❓ 1. Alias `WHERE` mein kyun nahi chalta?
`avg_sal` / `annual_salary` jaisa alias **step 5 (SELECT)** mein bana. `WHERE` **step 2** mein chal chuka — tab alias exist hi nahi tha.
```diff
- SELECT salary * 12 AS annual FROM employees WHERE annual > 800000;
-- ❌ Unknown column 'annual' in 'where clause'
+ SELECT salary * 12 AS annual FROM employees WHERE salary * 12 > 800000;
```
`ORDER BY` **step 7** mein hai, isliye wahan alias chalta hai ✅.

> [!NOTE]
> MySQL `GROUP BY` / `HAVING` mein bhi alias allow kar deta hai (ye MySQL ka extension hai, standard SQL nahi). **Interview mein safe jawab:** "Standard SQL mein alias `WHERE` mein nahi chalta."

### ❓ 2. Window function `WHERE` mein kyun nahi?
`ROW_NUMBER()` / `RANK()` ka result **step 5** mein banta hai, `WHERE` **step 2** mein hai → tab `rn` bana hi nahi.
👉 **Solution:** pehle ek **virtual table** banao (CTE ya subquery) jisme `rn` ban jaaye, phir **bahar** se `WHERE rn <= 2` lagao. (Detail → [L9](#l9), [L10](#l10))

### ❓ 3. Normal column pe condition vs window result pe condition
| Condition kispe | Kahan likh sakte ho |
| --- | --- |
| Normal column (`u1.email = u2.email`, `salary > 5`) | Seedha `JOIN ... ON` / `WHERE` mein ✅ (column table mein pehle se hai) |
| Window result (`rn`, `drnk`, `LAG(...)`) | ❌ seedha nahi → `FROM (subquery)` ya `WITH` (CTE) se virtual table banao, phir filter |

## ⚠️ Common Mistakes
```diff
- WHERE rn = 1                  -- rn abhi bana hi nahi
+ WITH t AS (SELECT ..., ROW_NUMBER() OVER (...) AS rn FROM ...)
+ SELECT * FROM t WHERE rn = 1;

- HAVING salary > 50000         -- salary group-level nahi, row-level hai
+ WHERE salary > 50000
```

## 🎯 Practice
**Q.** Is query ko chalne ke order mein number karo: `SELECT, FROM, ORDER BY, WHERE, GROUP BY, HAVING, LIMIT`
<details><summary>✅ Answer</summary>

`FROM (1) → WHERE (2) → GROUP BY (3) → HAVING (4) → SELECT (5) → ORDER BY (6) → LIMIT (7)`
</details>

## 📌 Quick Review
> **F**rom → **W**here → **G**roup → **H**aving → **S**elect (+window) → **D**istinct → **O**rder → **L**imit
> Yaad rakhne ka trick: **"F**ew **W**ise **G**uys **H**ave **S**ome **D**eep **O**pinions **L**ately**"** 😄

---

<a id="l5"></a>
# 🟡 Lesson 5 — JOINs: INNER, LEFT, RIGHT, FULL, CROSS (+ `ON` vs `WHERE`)

> [!NOTE]
> **Is lesson ke baad tum:** Sahi JOIN chunoge, `ON` aur `WHERE` ka farak (LEFT JOIN mein) samjhaoge, aur "LEFT JOIN chupke se INNER JOIN kyun ban gaya" wali galti kabhi nahi karoge.

## 🤔 WHY
Data **alag-alag tables** mein rakha jaata hai (taaki duplicate na ho — ise normalization kehte hain, [L13](#l13)). `employees` mein sirf `department_id` hai, department ka **naam** `departments` mein hai. Dono ko jodne ke liye **JOIN**.

## 📖 WHAT — JOIN = do tables ki rows ko ek **condition** (`ON`) ke basis pe jodna

| JOIN | Kya return karta hai | Unmatched rows ka kya? |
| --- | --- | --- |
| 🟢 **INNER JOIN** | Sirf **matching pairs** | Dono taraf ki **hat jaati hain** |
| 🔵 **LEFT JOIN** | Left table ki **saari rows** + right se match (nahi mila → right columns **NULL**) | Left ki bachti hain, right ki hat jaati hain |
| 🟠 **RIGHT JOIN** | Right table ki **saari rows** + left se match | Right ki bachti hain |
| 🟣 **FULL OUTER JOIN** | **Dono ki saari rows** | Dono ki bachti hain (⚠️ MySQL mein nahi) |
| ⚪ **CROSS JOIN** | **Har row × har row** (cartesian product) | Condition hoti hi nahi |

**Visual yaad rakhne ke liye** (A = left table, B = right table):

```text
INNER      →   sirf A ∩ B (beech ka hissa)
LEFT       →   poora A  + A∩B ka match
RIGHT      →   poora B  + A∩B ka match
FULL OUTER →   poora A  + poora B
LEFT anti  →   sirf A jisme B ka match NAHI   (LEFT JOIN ... WHERE B.key IS NULL)
```

> [!IMPORTANT]
> 🟣 **Rule (tumhare notes se):**
> - **INNER JOIN** → sirf matching pairs aate hain; unmatched exclude.
> - **LEFT JOIN** → left-side table ki saari rows rakhta hai. Right-side ka data match milne par aata hai; warna right-side columns **NULL**.

## ⚙️ HOW — Kaun sa JOIN chunein?

```mermaid
flowchart TD
    Q["Sawal padho"] --> A{"Kya <b>ek taraf ki saari rows</b><br/>chahiye, match ho ya na ho?"}
    A -- "Nahi, sirf matching" --> I["🟢 INNER JOIN"]
    A -- "Haan, left ki saari" --> L["🔵 LEFT JOIN"]
    A -- "Haan, dono ki saari" --> F["🟣 FULL OUTER JOIN"]
    A -- "Har combination chahiye" --> C["⚪ CROSS JOIN"]
    L --> N{"Sirf <b>unmatched</b> chahiye?"}
    N -- "Haan" --> AJ["LEFT JOIN + WHERE right.key IS NULL<br/>(ya NOT EXISTS → L7)"]
    style I fill:#4ade80,color:#000
    style L fill:#60a5fa,color:#000
    style F fill:#a78bfa,color:#000
    style C fill:#e5e7eb,color:#000
    style AJ fill:#f87171,color:#000
```

## 💻 CODE + Output

### 🟢 1. INNER JOIN — employee ke saath department ka naam
```sql
SELECT e.emp_id, e.emp_name, d.department_name
FROM employees e
INNER JOIN departments d
        ON e.department_id = d.department_id
ORDER BY e.emp_id;
```

**📤 Output:**

| emp_id | emp_name | department_name |
| --- | --- | --- |
| 1 | Rohan | Management |
| 2 | Amit | IT |
| 3 | Priya | QA |
| 4 | Neha | IT |
| 5 | Karan | IT |
| 6 | Sneha | QA |
| 7 | Vikas | QA |
| 8 | Isha | QA |


**Line-by-line:**
1. `FROM employees e` → `employees` ko chhota naam (alias) `e` diya
2. `INNER JOIN departments d` → `departments` ko `d` naam se jodo
3. `ON e.department_id = d.department_id` → **jodne ki shart**: FK = PK
4. Output mein `HR` department **nahi aaya** (uska koi employee nahi → match nahi).

### 🔵 2. LEFT JOIN — saare departments, chahe employee ho ya na ho
```sql
SELECT d.department_name, e.emp_name
FROM departments d
LEFT JOIN employees e
       ON d.department_id = e.department_id
ORDER BY d.department_id, e.emp_id;
```

**📤 Output:**

| department_name | emp_name |
| --- | --- |
| Management | Rohan |
| IT | Amit |
| IT | Neha |
| IT | Karan |
| QA | Priya |
| QA | Sneha |
| QA | Vikas |
| QA | Isha |
| HR | NULL |


> 🔵 `HR` ab dikh raha hai, `emp_name` = **NULL** ke saath. Left table (`departments`) ki **koi row delete nahi hui**.

### 🟠 3. RIGHT JOIN = LEFT JOIN ka mirror
```sql
-- Ye query upar wali LEFT JOIN query ka exact same result degi
SELECT d.department_name, e.emp_name
FROM employees e
RIGHT JOIN departments d
        ON d.department_id = e.department_id
ORDER BY d.department_id, e.emp_id;
```

**📤 Output:**

| department_name | emp_name |
| --- | --- |
| Management | Rohan |
| IT | Amit |
| IT | Neha |
| IT | Karan |
| QA | Priya |
| QA | Sneha |
| QA | Vikas |
| QA | Isha |
| HR | NULL |


> [!TIP]
> 🟢 Practice mein **RIGHT JOIN lagbhag kabhi nahi** use hota. Tables ki jagah badal kar LEFT JOIN likh do — padhne mein aasaan.

### 🟣 4. FULL OUTER JOIN — MySQL mein **nahi hota**, isliye `LEFT ∪ RIGHT`

PostgreSQL / SQL Server / Oracle mein seedha `FULL OUTER JOIN` hota hai. **MySQL mein trick:** LEFT JOIN + RIGHT JOIN ko `UNION` se jodo.

```sql
SELECT tc.test_case_id AS tc_id, tc.test_case_name, te.execution_id, te.test_case_id AS exec_tc_id
FROM test_cases tc
LEFT JOIN test_executions te ON tc.test_case_id = te.test_case_id
UNION
SELECT tc.test_case_id, tc.test_case_name, te.execution_id, te.test_case_id
FROM test_cases tc
RIGHT JOIN test_executions te ON tc.test_case_id = te.test_case_id
ORDER BY 3, 1;
```

**📤 Output:**

| tc_id | test_case_name | execution_id | exec_tc_id |
| --- | --- | --- | --- |
| 105 | Cart Test | NULL | NULL |
| 106 | Profile Test | NULL | NULL |
| 101 | Login Test | 1 | 101 |
| 101 | Login Test | 2 | 101 |
| 101 | Login Test | 3 | 101 |
| 102 | Logout Test | 4 | 102 |
| 103 | Payment Test | 5 | 103 |
| 103 | Payment Test | 6 | 103 |
| 104 | Invoice Test | 7 | 104 |
| NULL | NULL | 8 | 999 |


> 🔍 **Isme ek saath teen cheezein dikhti hain:**
> - `105`, `106` → test case hai par **kabhi run nahi hua** (execution_id = NULL)
> - `exec_tc_id = 999` → execution hai par **test case exist nahi karta** (orphan! `tc_id = NULL`)
> - baaki → normal matched rows
>
> ⚠️ `UNION` duplicates hatata hai (isliye matched rows 2 baar nahi aayin). `UNION ALL` lagate to double aatin → [L8](#l8).

### ⚪ 5. CROSS JOIN — har combination (🏭 Test Matrix!)
```sql
SELECT b.browser, o.os
FROM (SELECT 'Chrome' AS browser UNION SELECT 'Firefox') b
CROSS JOIN (SELECT 'Windows' AS os UNION SELECT 'Linux' UNION SELECT 'Mac') o
ORDER BY b.browser, o.os;
```

**📤 Output:**

| browser | os |
| --- | --- |
| Chrome | Linux |
| Chrome | Mac |
| Chrome | Windows |
| Firefox | Linux |
| Firefox | Mac |
| Firefox | Windows |


> 🏭 2 browsers × 3 OS = **6** test combinations. Cross-browser testing matrix aise hi banta hai.

## 🔥 `ON` vs `WHERE` — LEFT JOIN ka sabse bada trap

> [!IMPORTANT]
> 🟣 **Rule:** 
> - **INNER JOIN** mein condition `ON` mein likho ya `WHERE` mein → **result 100% same**.
> - **LEFT / RIGHT JOIN** mein `ON` vs `WHERE` → **result poori tarah badal jaata hai**.

**Sawal:** *"Saare departments dikhao, aur unke wo employees jinki salary > 80,000 hai."*

### 🟢 Case 1 — condition `ON` mein (✅ sahi)
```sql
SELECT d.department_name, e.emp_name, e.salary
FROM departments d
LEFT JOIN employees e
       ON d.department_id = e.department_id
      AND e.salary > 80000
ORDER BY d.department_id, e.emp_id;
```

**📤 Output:**

| department_name | emp_name | salary |
| --- | --- | --- |
| Management | Rohan | 150000 |
| IT | Amit | 90000 |
| IT | Neha | 95000 |
| QA | NULL | NULL |
| HR | NULL | NULL |


### 🔴 Case 2 — wahi condition `WHERE` mein (❌ galat)
```sql
SELECT d.department_name, e.emp_name, e.salary
FROM departments d
LEFT JOIN employees e
       ON d.department_id = e.department_id
WHERE e.salary > 80000
ORDER BY d.department_id, e.emp_id;
```

**📤 Output:**

| department_name | emp_name | salary |
| --- | --- | --- |
| Management | Rohan | 150000 |
| IT | Amit | 90000 |
| IT | Neha | 95000 |


> 🔴 `QA` aur `HR` **gayab!** Likha tha LEFT JOIN, par `WHERE` ki wajah se wo **chupke se INNER JOIN ban gaya.**

### 🧠 Aisa kyun hua? (step-by-step)

| Step | Case 1 (`ON`) | Case 2 (`WHERE`) |
| :-: | --- | --- |
| 1 | Jodte waqt hi dekha: kis employee ki salary > 80000 | Pehle **normal LEFT JOIN** hua → QA ke 4 employees (60000, 70000, 55000, 55000) aur HR ki NULL row bhi aa gayi |
| 2 | QA / HR mein koi match nahi mila | Ab `WHERE e.salary > 80000` chala |
| 3 | LEFT JOIN ka rule: left row **delete nahi hoti**, right columns `NULL` | QA ki salaries 80000 se kam → **FALSE** → rows hat gayi. HR ki `NULL > 80000` = **UNKNOWN** → wo bhi hat gayi |
| Result | ✅ 5 rows (QA, HR NULL ke saath bache) | ❌ 3 rows (QA, HR gayab) |

### 🏆 Golden Rules (ON vs WHERE)

| # | Situation | Condition kahan likhein |
| :-: | --- | :-: |
| 1 | **Right table** ki shart, aur left ki saari rows bachani hain | **`ON`** |
| 2 | **Left (main) table** se hi rows chhaantni hain (jaise sirf 'IT' aur 'QA' dept) | **`WHERE`** |
| 3 | Jaanboojhkar **unmatched rows** dhundni hain (jaise "jis dept mein ek bhi employee nahi") | **`WHERE right.key IS NULL`** ← ye ek hi case hai jab right-table ki shart `WHERE` mein jaati hai |

**Rule 3 ka example (Anti-Join):**
```sql
SELECT d.department_name
FROM departments d
LEFT JOIN employees e ON d.department_id = e.department_id
WHERE e.emp_id IS NULL;
```

**📤 Output:**

| department_name |
| --- |
| HR |


## 💥 Row Explosion — One-to-Many JOIN ka COUNT pe asar

Ek test case ke **kai** executions ho sakte hain (one-to-many). JOIN ke baad rows **badh jaati hain**:

```sql
SELECT COUNT(*)                     AS rows_after_join,
       COUNT(DISTINCT tc.test_case_id) AS real_test_cases
FROM test_cases tc
LEFT JOIN test_executions te ON tc.test_case_id = te.test_case_id;
```

**📤 Output:**

| rows_after_join | real_test_cases |
| --- | --- |
| 9 | 6 |


> 🟡 Test cases **6** hain, par JOIN ke baad **9** rows (101 ke 3 runs, 103 ke 2 runs...). Isliye JOIN ke baad **`COUNT(*)` se "kitne test cases" mat gino** → `COUNT(DISTINCT ...)` use karo.

## 🏭 Real-world (SDET)
- UI test ne order banaya → `orders JOIN customers` se verify karo ki **sahi customer ke naam** pe order bana
- Test report: `test_executions JOIN test_cases` se **module-wise** pass/fail
- Data-quality check: `LEFT JOIN ... IS NULL` se **orphan records** pakdo

## ⚠️ Common Mistakes
```diff
- FROM employees e, departments d             -- ON bhool gaye → CROSS JOIN (8 × 4 = 32 rows!)
+ FROM employees e JOIN departments d ON e.department_id = d.department_id

- ON e.emp_id = d.department_id               -- galat keys jodin → bekaar result
+ ON e.department_id = d.department_id        -- FK = PK

- LEFT JOIN ... WHERE right_table.col > 5     -- LEFT JOIN INNER ban gaya
+ LEFT JOIN ... ON ... AND right_table.col > 5

- SELECT department_id FROM e JOIN d ...      -- ❌ Column 'department_id' is ambiguous
+ SELECT e.department_id ...                  -- ✅ alias.column likho
```

## 🎯 Practice

**Q1.** Har test case ka **execution count** nikaalo — jin test cases ka koi run nahi hua unka `0` aana chahiye.
<details><summary>✅ Solution</summary>

```sql
SELECT tc.test_case_id, tc.test_case_name, COUNT(te.execution_id) AS runs
FROM test_cases tc
LEFT JOIN test_executions te ON tc.test_case_id = te.test_case_id
GROUP BY tc.test_case_id, tc.test_case_name
ORDER BY tc.test_case_id;
```

**📤 Output:**

| test_case_id | test_case_name | runs |
| --- | --- | --- |
| 101 | Login Test | 3 |
| 102 | Logout Test | 1 |
| 103 | Payment Test | 2 |
| 104 | Invoice Test | 1 |
| 105 | Cart Test | 0 |
| 106 | Profile Test | 0 |

💡 `COUNT(te.execution_id)` use kiya, `COUNT(*)` nahi — kyunki `COUNT(*)` NULL wali row ko bhi 1 gin leta (105 ke liye 1 aata, 0 nahi).
</details>

**Q2.** **Orphan executions** nikaalo (jinka test case, `test_cases` mein hai hi nahi).
<details><summary>✅ Solution</summary>

```sql
SELECT te.execution_id, te.test_case_id
FROM test_executions te
LEFT JOIN test_cases tc ON te.test_case_id = tc.test_case_id
WHERE tc.test_case_id IS NULL;
```

**📤 Output:**

| execution_id | test_case_id |
| --- | --- |
| 8 | 999 |

</details>

**Q3.** Sirf **QA department** ke employees ke naam, department naam ke saath.
<details><summary>✅ Solution</summary>

```sql
SELECT e.emp_name, d.department_name
FROM employees e
JOIN departments d ON e.department_id = d.department_id
WHERE d.department_name = 'QA'
ORDER BY e.emp_id;
```

**📤 Output:**

| emp_name | department_name |
| --- | --- |
| Priya | QA |
| Sneha | QA |
| Vikas | QA |
| Isha | QA |

</details>

## 📌 Quick Review
- INNER = matching only · LEFT = left ki saari + match · FULL = dono ki saari (MySQL: `UNION`)
- LEFT JOIN mein **right table ki shart `ON` mein**, warna INNER ban jaata hai
- Unmatched dhundna → `LEFT JOIN ... WHERE right.key IS NULL`
- One-to-many JOIN rows badhata hai → `COUNT(DISTINCT)` sambhal ke

---

<a id="l6"></a>
# 🟡 Lesson 6 — Self Join

> [!NOTE]
> **Is lesson ke baad tum:** Self Join ke 4 patterns pehchaan paoge, **mirror duplicates** ko `<` se hatana seekhoge, aur INNER vs LEFT sahi chunoge.

## 🤔 WHY
Kabhi-kabhi relationship **ek hi table ke andar** hoti hai:
- 👔 Employee → uska **manager** (manager bhi isi `employees` table mein hai)
- 👥 Ek hi module pe kaam karne wale **do testers ki jodi**
- ⏱️ Ek test **pehle fail hua, baad mein pass** hua (same table ki do rows ki tulna)

## 📖 WHAT
**Self Join koi naya keyword nahi hai.** Ye ek normal JOIN hai jisme **same table ko do alag alias** ke saath jodte hain. Soch lo ki table ki **do photocopy** bana li:

```text
   employees (e)  ← "employee wali copy"          employees (m)  ← "manager wali copy"
   ┌────────┬─────────┬────────────┐              ┌────────┬─────────┐
   │ emp_id │ emp_name│ manager_id │ ───────────► │ emp_id │ emp_name│
   │   4    │  Neha   │     2      │  e.manager_id│   2    │  Amit   │
   └────────┴─────────┴────────────┘   = m.emp_id └────────┴─────────┘
```

## ⚙️ HOW — Pattern 1: Hierarchy (Employee → Manager)

**Sawal:** *"Saare employees aur unke managers ki list."*

### 🟢 LEFT JOIN (✅ sahi — CEO bachta hai)
```sql
SELECT e.emp_name AS employee,
       m.emp_name AS manager
FROM employees e
LEFT JOIN employees m
       ON e.manager_id = m.emp_id
ORDER BY e.emp_id;
```

**📤 Output:**

| employee | manager |
| --- | --- |
| Rohan | NULL |
| Amit | Rohan |
| Priya | Rohan |
| Neha | Amit |
| Karan | Amit |
| Sneha | Priya |
| Vikas | Priya |
| Isha | Priya |


### 🔴 INNER JOIN (CEO gayab!)
```sql
SELECT e.emp_name AS employee,
       m.emp_name AS manager
FROM employees e
INNER JOIN employees m
        ON e.manager_id = m.emp_id
ORDER BY e.emp_id;
```

**📤 Output:**

| employee | manager |
| --- | --- |
| Amit | Rohan |
| Priya | Rohan |
| Neha | Amit |
| Karan | Amit |
| Sneha | Priya |
| Vikas | Priya |
| Isha | Priya |


> 🔴 **Rohan (CEO) report se gayab.** Uska `manager_id = NULL` hai → `NULL = kuch bhi` kabhi TRUE nahi → match nahi → INNER JOIN ne row hata di.

## 🧭 INNER vs LEFT — ek hi sawal decide karta hai

> **"Kya bina manager / bina partner wali row bhi output mein dikhni chahiye?"**

| Situation | JOIN | Example |
| --- | :-: | --- |
| Sirf wahi chahiye jinka **matching partner mojood** ho | **INNER** | "Jinki salary apne manager se zyada hai", "jo test pehle fail hua aur baad mein pass bhi hua" |
| Table ka **har record** dikhna chahiye, partner ho ya na ho | **LEFT** | "Saare employees (CEO samet)" |

## ⚙️ Pattern 2: Row ko apne "parent" se compare karna

**Sawal:** *"Wo employees jinki salary unke manager se zyada hai."*
(CEO ka manager hi nahi → tulna ka sawal nahi uthta → **INNER JOIN**)

```sql
SELECT e.emp_name AS employee, e.salary AS emp_salary,
       m.emp_name AS manager,  m.salary AS mgr_salary
FROM employees e
INNER JOIN employees m ON e.manager_id = m.emp_id
WHERE e.salary > m.salary
ORDER BY e.emp_id;
```

**📤 Output:**

| employee | emp_salary | manager | mgr_salary |
| --- | --- | --- | --- |
| Neha | 95000 | Amit | 90000 |
| Sneha | 70000 | Priya | 60000 |


> 🏭 Ye "data anomaly" jaisa hai — real project mein aise queries se **business rule violations** pakdi jaati hain.

## ⚙️ Pattern 3: Pairs banana — **Duplicate / Mirror rows** ki samasya

**Sawal:** *"Ek hi module pe kaam karne wale testers ki jodiyan banao."* Table `test_team`:
| emp_id | emp_name | module |
| --- | --- | --- |
| 1 | Amit | Billing |
| 2 | Priya | Billing |
| 3 | Rahul | Auth |

### ❌ Step 0: Seedha JOIN (galat)
```sql
SELECT t1.emp_name AS tester_1, t2.emp_name AS tester_2
FROM test_team t1
JOIN test_team t2 ON t1.module = t2.module
ORDER BY t1.emp_id, t2.emp_id;
```

**📤 Output:**

| tester_1 | tester_2 |
| --- | --- |
| Amit | Amit |
| Amit | Priya |
| Priya | Amit |
| Priya | Priya |
| Rahul | Rahul |


SQL **har row ko har matching row se** jodta hai, isliye 2 tarah ke kachre aate hain:

| Row | Kya hai? |
| --- | --- |
| Amit – Amit, Priya – Priya, Rahul – Rahul | 🔴 **Self match** (khud se khud ki jodi) |
| Amit – Priya **aur** Priya – Amit | 🔴 **Mirror duplicate** (ek hi jodi, ulte order mein) |
| Amit – Priya | 🟢 Valid pair |

### 🟡 Step A: Self-match hatao → `!=`
```sql
SELECT t1.emp_name AS tester_1, t2.emp_name AS tester_2
FROM test_team t1
JOIN test_team t2 ON t1.module = t2.module
                 AND t1.emp_id != t2.emp_id
ORDER BY t1.emp_id, t2.emp_id;
```

**📤 Output:**

| tester_1 | tester_2 |
| --- | --- |
| Amit | Priya |
| Priya | Amit |


> Self-match gaye, par **Amit–Priya aur Priya–Amit dono** abhi bhi aa rahe hain.

### 🟢 Step B: Mirror bhi hatao → `<` (brahmastra)
```sql
SELECT t1.emp_name AS tester_1, t2.emp_name AS tester_2
FROM test_team t1
JOIN test_team t2 ON t1.module = t2.module
                 AND t1.emp_id < t2.emp_id
ORDER BY t1.emp_id, t2.emp_id;
```

**📤 Output:**

| tester_1 | tester_2 |
| --- | --- |
| Amit | Priya |


### 🔍 `<` kaise kaam karta hai?
- Amit ki id = `1`, Priya ki id = `2`
- `1 < 2` → **TRUE** → row aayi: **Amit – Priya** ✅
- `2 < 1` → **FALSE** → row bahar: ~~Priya – Amit~~ ❌
- `1 < 1` → **FALSE** → self-match bhi apne aap bahar ✅

> `<` ek hi condition se **dono kachre** (self + mirror) hata deta hai. Isliye `DISTINCT` ki zaroorat hi nahi, aur query tez rehti hai.

### 📐 Rows ka formula (n = ek group ke log)

| Condition | Rows | n = 3 ke liye |
| --- | :-: | :-: |
| Koi extra condition nahi | n × n | 9 |
| `!=` | n × (n − 1) | 6 |
| `<` | n × (n − 1) / 2 | **3** (unique pairs) |

> [!IMPORTANT]
> 🟣 **Interview Tip:** Unique pairs banane ho to hamesha **`t1.id < t2.id`** lagao.

## ⚙️ Pattern 4: Same table ki do rows ko time ke order mein compare karna

**Sawal:** *"Wo test cases jo pehle FAIL hue aur baad mein PASS hue."* (fix hua ya flaky hai)

```sql
SELECT f.test_case_id,
       f.execution_id AS failed_run,  f.executed_at AS failed_at,
       p.execution_id AS passed_run,  p.executed_at AS passed_at
FROM test_executions f
JOIN test_executions p
  ON  f.test_case_id = p.test_case_id     -- same test
  AND f.status = 'FAIL'
  AND p.status = 'PASS'
  AND f.executed_at < p.executed_at       -- fail pehle, pass baad mein
ORDER BY f.test_case_id;
```

**📤 Output:**

| test_case_id | failed_run | failed_at | passed_run | passed_at |
| --- | --- | --- | --- | --- |
| 101 | 2 | 2026-11-01 11:00:00 | 3 | 2026-11-01 12:00:00 |
| 103 | 5 | 2026-11-01 11:30:00 | 6 | 2026-11-01 14:00:00 |


> 🏭 **Flaky / fixed test detection.** 101 aur 103 dono fail → phir pass. (Test `104` fail hua par kabhi pass nahi hua → **INNER JOIN ne usse hata diya** ✅ jo hum chahte the.)
> *(Same cheez ko aage Window Function `LAG` se bhi kar sakte hain → [L11](#l11).)*

## 🧰 Alias dena zaroori hai
Self join mein **same table ke do naam** (`e`/`m`, `t1`/`t2`, `current_run`/`previous_run`) dena **mandatory** hai, warna SQL ko pata hi nahi chalega kaun si copy ki baat ho rahi hai (`Not unique table/alias` error).

## ⚠️ Common Mistakes
```diff
- JOIN employees ON manager_id = emp_id        -- ❌ alias nahi → ambiguous / not unique error
+ JOIN employees m ON e.manager_id = m.emp_id

- Pairs ke liye: ON t1.module = t2.module     -- self + mirror duplicates
+ ON t1.module = t2.module AND t1.emp_id < t2.emp_id

- Hierarchy report mein INNER JOIN             -- CEO gayab
+ LEFT JOIN
```

## 🎯 Practice

**Q1.** Har **manager** ke kitne **direct reports** hain? (sabse zyada pehle)
<details><summary>✅ Solution</summary>

```sql
SELECT m.emp_name AS manager, COUNT(*) AS direct_reports
FROM employees e
JOIN employees m ON e.manager_id = m.emp_id
GROUP BY m.emp_id, m.emp_name
ORDER BY direct_reports DESC, manager;
```

**📤 Output:**

| manager | direct_reports |
| --- | --- |
| Priya | 3 |
| Amit | 2 |
| Rohan | 2 |

</details>

**Q2.** Ek hi manager ke neeche kaam karne wale **colleague pairs** nikaalo (unique pairs).
<details><summary>✅ Solution</summary>

```sql
SELECT a.emp_name AS colleague_1, b.emp_name AS colleague_2, a.manager_id
FROM employees a
JOIN employees b ON a.manager_id = b.manager_id
                AND a.emp_id < b.emp_id
ORDER BY a.manager_id, a.emp_id, b.emp_id;
```

**📤 Output:**

| colleague_1 | colleague_2 | manager_id |
| --- | --- | --- |
| Amit | Priya | 1 |
| Neha | Karan | 2 |
| Sneha | Vikas | 3 |
| Sneha | Isha | 3 |
| Vikas | Isha | 3 |

💡 `a.manager_id = b.manager_id` mein CEO (NULL) apne aap bahar ho gaya (NULL = NULL TRUE nahi hota).
</details>

## 📌 Quick Review
1. Table ko **do alag alias** do (`e`/`m`, `t1`/`t2`)
2. Pairs → **`t1.id < t2.id`** (self + mirror dono khatam)
3. Parent ke bina wali row chahiye → **LEFT**, sirf match chahiye → **INNER**

---

<a id="l7"></a>
# 🟠 Lesson 7 — Subquery, EXISTS, NOT EXISTS & Anti-Join

> [!NOTE]
> **Is lesson ke baad tum:** "Never / Without / No / Not present" type ke sawal (**Anti-Join**) 3 tarikon se solve karoge, aur **`NOT IN` ka NULL trap** samjhaoge — ye SDET interviews ka sabse bar-bar poochha jaane wala pattern hai.

## 🤔 WHY
Kuch sawaal ek query se solve nahi hote:
- *"Jin employees ki salary **company ki average se zyada** hai"* → pehle average nikaalo, phir compare
- *"Wo test cases jo **kabhi run hi nahi hue**"* → ek table mein hai, doosri mein **nahi**
Iske liye **query ke andar query** (subquery) chahiye.

## 📖 WHAT

**Subquery** = ek query jo kisi doosri query ke andar likhi hai (brackets `( )` mein).

| Type | Kya return karta hai | Kahan use hota hai |
| --- | --- | --- |
| **Scalar subquery** | **Ek hi value** (1 row, 1 col) | `WHERE salary > (SELECT AVG(...))` |
| **Multi-row subquery** | Values ki list | `WHERE id IN (SELECT ...)` |
| **Correlated subquery** | Andar wali query **bahar ki row ke column** ko use karti hai | Har outer row ke liye alag chalti hai |
| **Derived table** | Ek poori table | `FROM (SELECT ...) AS t` |
| **EXISTS** | **TRUE / FALSE** (kya kam se kam 1 row mili?) | `WHERE EXISTS (SELECT 1 ...)` |

## 💻 CODE + Output

### 1️⃣ Scalar subquery — company average se zyada kamane wale
```sql
SELECT emp_name, salary
FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees)
ORDER BY emp_id;
```

**📤 Output:**

| emp_name | salary |
| --- | --- |
| Rohan | 150000 |
| Amit | 90000 |
| Neha | 95000 |


> Andar wali query ne **80625** (company average) nikaali; bahar wali ne usse compare kiya.

### 2️⃣ `IN` — wo test cases jinka kabhi FAIL hua
```sql
SELECT test_case_id, test_case_name
FROM test_cases
WHERE test_case_id IN (SELECT test_case_id
                       FROM test_executions
                       WHERE status = 'FAIL')
ORDER BY test_case_id;
```

**📤 Output:**

| test_case_id | test_case_name |
| --- | --- |
| 101 | Login Test |
| 103 | Payment Test |
| 104 | Invoice Test |


### 3️⃣ Correlated subquery — apne **department ki average** se zyada kamane wale
```sql
SELECT e.emp_name, e.department_id, e.salary
FROM employees e
WHERE e.salary > (SELECT AVG(x.salary)
                  FROM employees x
                  WHERE x.department_id = e.department_id)
ORDER BY e.emp_id;
```

**📤 Output:**

| emp_name | department_id | salary |
| --- | --- | --- |
| Amit | 20 | 90000 |
| Neha | 20 | 95000 |
| Sneha | 30 | 70000 |


**Kaise chalta hai?** Bahar ki har row ke liye andar wali query **dobara chalti hai** (us row ke `department_id` ke saath):
- Amit (IT) → IT ki avg = 85000 → 90000 > 85000 ✅
- Karan (IT) → 70000 > 85000? ❌
- Rohan (Mgmt) → avg = 150000 (sirf wohi) → 150000 > 150000? ❌

---

## 🔎 EXISTS / NOT EXISTS — pardey ke peeche

`EXISTS` **data wapas nahi laata**. Wo sirf ek **Boolean check** hai: *"andar wali query se kam se kam 1 row mili?"* → TRUE / FALSE.

```sql
SELECT tc.test_case_id, tc.test_case_name
FROM test_cases tc
WHERE EXISTS (SELECT 1
              FROM test_executions te
              WHERE te.test_case_id = tc.test_case_id)
ORDER BY tc.test_case_id;
```

**📤 Output:**

| test_case_id | test_case_name |
| --- | --- |
| 101 | Login Test |
| 102 | Logout Test |
| 103 | Payment Test |
| 104 | Invoice Test |


### 🪜 Step-by-step (`NOT EXISTS` version ke liye)

| Step | Kya hota hai |
| :-: | --- |
| 1 | Bahar ki query (`test_cases`) **pehli row** uthati hai: `101` (Login Test) |
| 2 | Andar ki query se poochhti hai: *"`test_executions` mein `test_case_id = 101` hai?"* |
| 3 | Pehli matching row (`execution_id = 1`) milte hi SQL **ruk jaata hai** (aage ki lakhon rows scan nahi karta) → `EXISTS = TRUE` |
| 4 | Humne `NOT EXISTS` likha → `NOT TRUE = FALSE` → **101 output mein nahi aayega** |
| 5 | Ab `105` (Cart Test) uthayi |
| 6 | Andar `105` kahin nahi mila → `EXISTS = FALSE` |
| 7 | `NOT FALSE = TRUE` → **105 output mein aa gaya** ✅ |

### ❓ `SELECT 1` hi kyun?
`EXISTS` ko column ke data se matlab nahi, bas "row hai ya nahi". Isliye convention hai `SELECT 1` (ya `SELECT *`) likhna.

> [!NOTE]
> **🔧 Correction (galatfehmi):** Aksar kaha jaata hai "`SELECT *` memory kharch karta hai, `SELECT 1` bachata hai". **Modern databases mein ye sach nahi** — optimizer `EXISTS` ke andar ki select-list ko ignore karta hai. `SELECT 1` bas ek **readable convention** hai ("mujhe columns se matlab nahi"). Interview mein ye "performance" ka reason mat dena.

---

## 🧨 Anti-Join Pattern — "Missing Records"

> [!IMPORTANT]
> 🟣 **Pehchaan kaise?** Sawaal mein ye shabd dikhe to **Anti-Join** hai:
> | Keyword | Example |
> | --- | --- |
> | **"Never ..."** | Test cases never executed · Users who never logged in |
> | **"Without ..." / "No ..."** | Departments with no employees · Failed tests without a defect_id |
> | **"Does not exist" / "Not present in ..."** | Record not present in execution table |

### 🧩 3-step template (kabhi galat nahi hoga)

| Step | Sawal khud se pucho | Hamare case mein |
| :-: | --- | --- |
| 1 | **Master list** kaun si hai? (jisme se chhaantna hai) | `test_cases` → **bahar** ki query |
| 2 | **Checking list** kaun si hai? (jahan record dhundna hai) | `test_executions` → `NOT EXISTS` ke **andar** |
| 3 | Dono ko jodne wali **key** kya hai? | `tc.test_case_id = te.test_case_id` |

Template: `WHERE NOT EXISTS (SELECT 1 FROM <Checking_Table> WHERE <Key_Match>)`

### 🏆 Tareeka 1: `NOT EXISTS` (safe default)
```sql
SELECT tc.test_case_id, tc.test_case_name, tc.module
FROM test_cases tc
WHERE NOT EXISTS (SELECT 1
                  FROM test_executions te
                  WHERE te.test_case_id = tc.test_case_id)
ORDER BY tc.test_case_id;
```

**📤 Output:**

| test_case_id | test_case_name | module |
| --- | --- | --- |
| 105 | Cart Test | Cart |
| 106 | Profile Test | Profile |


### 🥈 Tareeka 2: `LEFT JOIN ... IS NULL`
```sql
SELECT tc.test_case_id, tc.test_case_name, tc.module
FROM test_cases tc
LEFT JOIN test_executions te
       ON tc.test_case_id = te.test_case_id
WHERE te.execution_id IS NULL
ORDER BY tc.test_case_id;
```

**📤 Output:**

| test_case_id | test_case_name | module |
| --- | --- | --- |
| 105 | Cart Test | Cart |
| 106 | Profile Test | Profile |


### 🥉 Tareeka 3: `NOT IN` (⚠️ sambhal ke)
```sql
SELECT test_case_id, test_case_name, module
FROM test_cases
WHERE test_case_id NOT IN (SELECT test_case_id
                           FROM test_executions
                           WHERE test_case_id IS NOT NULL)
ORDER BY test_case_id;
```

**📤 Output:**

| test_case_id | test_case_name | module |
| --- | --- | --- |
| 105 | Cart Test | Cart |
| 106 | Profile Test | Profile |


> 🟢 Teeno ka answer same: **105 (Cart Test)** aur **106 (Profile Test)**. `999` (orphan) result mein isliye nahi aaya kyunki wo `test_cases` mein hai hi nahi — humne `test_cases` ko master list rakha.

### 💣 `NOT IN` ka NULL Trap (live demo)

**Sawal:** *"Wo employees jo kisi ke manager nahi hain."* (`manager_id` column mein CEO ka **NULL** hai!)

```sql
SELECT emp_name
FROM employees
WHERE emp_id NOT IN (SELECT manager_id FROM employees);
```

**📤 Output:**

_(0 rows — kuch bhi return nahi hua)_


> 🔴 **0 rows!** Jabki Neha, Karan, Sneha, Vikas, Isha kisi ke manager nahi hain. **Silent wrong answer** — na error, na warning.

**Kyun?** `5 NOT IN (1, 2, 3, NULL)` internally aisa ban jaata hai:
```text
5 <> 1  AND  5 <> 2  AND  5 <> 3  AND  5 <> NULL
 TRUE       TRUE        TRUE        UNKNOWN      →  TRUE AND UNKNOWN = UNKNOWN  →  row reject
```
Ek bhi NULL aaya to **poora `NOT IN` kabhi TRUE nahi hota.**

✅ **Fix 1 — `NOT EXISTS`** (NULL se kabhi kharab nahi hota):
```sql
SELECT e.emp_name
FROM employees e
WHERE NOT EXISTS (SELECT 1 FROM employees x WHERE x.manager_id = e.emp_id)
ORDER BY e.emp_id;
```

**📤 Output:**

| emp_name |
| --- |
| Neha |
| Karan |
| Sneha |
| Vikas |
| Isha |


✅ **Fix 2 — subquery mein `WHERE manager_id IS NOT NULL`** lagao.

### 📊 Teeno tareeke — kab kaunsa?

| Tareeka | Kab use karein | Faayda | Nuksaan / Risk |
| --- | --- | --- | --- |
| **`NOT EXISTS`** | **Default choice** — jab sirf "record dusri table mein nahi hai" check karna ho | NULL se kabhi galat nahi hota; padhne mein clear | — |
| **`LEFT JOIN ... IS NULL`** | Jab JOIN ke saath dusri table ke columns bhi dikhane hon, ya JOIN mein zyada comfortable ho | Familiar syntax | `IS NULL` wale column ko galat chunna (nullable column) bug laata hai |
| **`NOT IN`** | Sirf **chhoti fixed list** pe: `status NOT IN ('PASS','SKIPPED')` | Short, readable | 🔴 **NULL Trap** — subquery mein NULL aaya to 0 rows |

> [!NOTE]
> **🔧 Correction (performance ke baare mein):** Kaha jaata hai "NOT EXISTS sabse tez". **Sach ye hai:** MySQL 8 / PostgreSQL jaise modern optimizers aksar `NOT EXISTS`, `LEFT JOIN IS NULL` aur `NOT IN` ko **ek hi anti-join plan** mein badal dete hain, to speed aksar **barabar** hoti hai. **Asli farak = correctness (NULL safety) + readability.** Shak ho to `EXPLAIN` chalao ([L14](#l14)). Interview mein bolo: *"NOT EXISTS default, kyunki NULL-safe hai."*

### 🆚 `IN` vs `EXISTS` (positive version)

| | `IN (subquery)` | `EXISTS (subquery)` |
| --- | --- | --- |
| Kaam | Value list se match | Row ka **hona/na hona** check |
| NULL handling | NULL list mein ho to confusing | Safe |
| Kab | Chhoti list / simple value match | Correlated check, bade data pe |

## 🏭 Real-world (SDET)
| Sawal | Pattern |
| --- | --- |
| Jo test cases kabhi run nahi hue (**coverage gap**) | `NOT EXISTS` |
| Failed tests jinka **defect log nahi hua** | `WHERE status='FAIL' AND defect_id IS NULL` |
| Orders jinke **customer record nahi hai** (orphan) | `LEFT JOIN ... IS NULL` |
| Users jo **kabhi login nahi hue** | `NOT EXISTS` |

## ⚠️ Common Mistakes
```diff
- WHERE id NOT IN (SELECT nullable_col FROM t)       -- NULL aaya to 0 rows
+ WHERE NOT EXISTS (SELECT 1 FROM t WHERE t.col = id)

- LEFT JOIN te ... WHERE te.status = 'PASS'          -- anti-join nahi, ye INNER ban gaya
+ LEFT JOIN te ... WHERE te.execution_id IS NULL     -- sirf unmatched chahiye

- NOT EXISTS (SELECT 1 FROM te)                      -- correlation bhool gaye → andar hamesha row mil jayegi
+ NOT EXISTS (SELECT 1 FROM te WHERE te.test_case_id = tc.test_case_id)
```

## 🎯 Practice

**Q1.** Wo **customers** nikaalo jinhone kabhi order nahi diya.
<details><summary>✅ Solution</summary>

```sql
SELECT c.customer_id, c.customer_name
FROM customers c
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id);
```

**📤 Output:**

| customer_id | customer_name |
| --- | --- |
| 204 | Dev |

</details>

**Q2.** Wo **test cases jo kabhi FAIL nahi hue**. (⚠️ socho: kya ye "hamesha PASS hue" ke barabar hai?)
<details><summary>✅ Solution</summary>

```sql
SELECT tc.test_case_id, tc.test_case_name
FROM test_cases tc
WHERE NOT EXISTS (SELECT 1 FROM test_executions te
                  WHERE te.test_case_id = tc.test_case_id
                    AND te.status = 'FAIL')
ORDER BY tc.test_case_id;
```

**📤 Output:**

| test_case_id | test_case_name |
| --- | --- |
| 102 | Logout Test |
| 105 | Cart Test |
| 106 | Profile Test |

💡 **105 aur 106 bhi aaye**, jabki wo kabhi run hi nahi hue! "Never failed" ≠ "always passed". Agar "kam se kam ek baar run hua aur kabhi fail nahi hua" chahiye, to **`EXISTS` + `NOT EXISTS`** dono chahiye.
</details>

**Q3.** Wo **departments** jinme ek bhi employee nahi.
<details><summary>✅ Solution</summary>

```sql
SELECT d.department_name
FROM departments d
WHERE NOT EXISTS (SELECT 1 FROM employees e WHERE e.department_id = d.department_id);
```

**📤 Output:**

| department_name |
| --- |
| HR |

</details>

## 📌 Quick Review
- "never / without / no / not present" → **Anti-Join** → default **`NOT EXISTS`**
- `NOT IN` + subquery mein NULL = **0 rows (silent bug)**
- `SELECT 1` convention hai, performance trick nahi

---

<a id="l8"></a>
# 🟡 Lesson 8 — CASE, NULL Functions, UNION & Useful Functions

> [!NOTE]
> **Is lesson ke baad tum:** SQL mein `if-else` (CASE) likh paoge, pass-rate jaise **conditional aggregation** nikaaloge, NULL ko handle karoge, aur `UNION` vs `UNION ALL` ka farak bata paoge.

## 🤔 WHY
Reports mein har baar raw data nahi chahiye hota — categories ("FAST/SLOW"), percentages, "NULL ki jagah kuch aur" chahiye hota hai. QA dashboards ka 80% yahi hai.

## 📖 WHAT

| Tool | Kaam |
| --- | --- |
| `CASE WHEN ... THEN ... ELSE ... END` | SQL ka **if / else if / else** |
| `COALESCE(a, b, c)` | Pehli **non-NULL** value |
| `IFNULL(a, b)` | (MySQL only) a NULL ho to b |
| `NULLIF(a, b)` | a = b ho to **NULL**, warna a (divide-by-zero se bachne ke liye) |
| `UNION` / `UNION ALL` | Do queries ki rows **ek ke neeche ek** |

## 💻 CODE + Output

### 1️⃣ `CASE` — duration ko category mein badlo
```sql
SELECT execution_id, duration_sec,
       CASE
           WHEN duration_sec < 10  THEN 'FAST'
           WHEN duration_sec <= 18 THEN 'NORMAL'
           ELSE 'SLOW'
       END AS speed
FROM test_executions
ORDER BY execution_id;
```

**📤 Output:**

| execution_id | duration_sec | speed |
| --- | --- | --- |
| 1 | 12 | NORMAL |
| 2 | 15 | NORMAL |
| 3 | 10 | NORMAL |
| 4 | 8 | FAST |
| 5 | 20 | SLOW |
| 6 | 18 | NORMAL |
| 7 | 25 | SLOW |
| 8 | 5 | FAST |


> 🔍 `CASE` upar se neeche check karta hai, **pehla TRUE milte hi ruk jaata hai**. Isliye 2nd `WHEN` mein `>= 10` likhna zaroori nahi.

### 2️⃣ 🏭 Conditional Aggregation — Pass % har test ka
```sql
SELECT test_case_id,
       COUNT(*) AS total_runs,
       SUM(CASE WHEN status = 'PASS' THEN 1 ELSE 0 END) AS passed,
       SUM(CASE WHEN status = 'FAIL' THEN 1 ELSE 0 END) AS failed,
       ROUND(100.0 * SUM(CASE WHEN status = 'PASS' THEN 1 ELSE 0 END) / COUNT(*), 2) AS pass_pct
FROM test_executions
GROUP BY test_case_id
ORDER BY test_case_id;
```

**📤 Output:**

| test_case_id | total_runs | passed | failed | pass_pct |
| --- | --- | --- | --- | --- |
| 101 | 3 | 2 | 1 | 66.67 |
| 102 | 1 | 1 | 0 | 100 |
| 103 | 2 | 1 | 1 | 50 |
| 104 | 1 | 0 | 1 | 0 |
| 999 | 1 | 1 | 0 | 100 |


> 🔵 **Trick:** `SUM(CASE WHEN condition THEN 1 ELSE 0 END)` = "condition kitni baar sach hui" (COUNT with condition).
> `100.0 *` isliye likha ki integer division se `66.67` ki jagah `66` na aaye.

### 3️⃣ Flaky tests — jinke paas PASS bhi hai FAIL bhi
```sql
SELECT test_case_id,
       COUNT(*) AS runs,
       COUNT(DISTINCT status) AS distinct_statuses
FROM test_executions
GROUP BY test_case_id
HAVING COUNT(DISTINCT status) > 1
ORDER BY test_case_id;
```

**📤 Output:**

| test_case_id | runs | distinct_statuses |
| --- | --- | --- |
| 101 | 3 | 2 |
| 103 | 2 | 2 |


### 4️⃣ `COALESCE` — NULL ki jagah readable text
```sql
SELECT execution_id, status,
       COALESCE(CAST(defect_id AS CHAR), 'NO DEFECT LOGGED') AS defect
FROM test_executions
WHERE status = 'FAIL'
ORDER BY execution_id;
```

**📤 Output:**

| execution_id | status | defect |
| --- | --- | --- |
| 2 | FAIL | 5001 |
| 5 | FAIL | NO DEFECT LOGGED |
| 7 | FAIL | 5002 |


> 🏭 Execution **5** FAIL hua par defect log nahi hua — report mein **'NO DEFECT LOGGED'** dikhega.

### 5️⃣ `NULLIF` — divide-by-zero se bachao
```sql
SELECT 100.0 / NULLIF(0, 0) AS safe_division;
```

**📤 Output:**

| safe_division |
| --- |
| NULL |


> `NULLIF(0, 0)` → `NULL`, aur `100 / NULL` = `NULL` (crash nahi). SQL Server / PostgreSQL mein seedha `100 / 0` **error** deta hai; MySQL NULL de deta hai (mode ke hisaab se warning/error).

### 6️⃣ `UNION` vs `UNION ALL`
```sql
SELECT COUNT(*) AS rows_with_union_all
FROM (SELECT module FROM test_cases
      UNION ALL
      SELECT module FROM test_team) x;
```

**📤 Output:**

| rows_with_union_all |
| --- |
| 9 |


```sql
SELECT module
FROM test_cases
UNION
SELECT module
FROM test_team
ORDER BY module;
```

**📤 Output:**

| module |
| --- |
| Auth |
| Billing |
| Cart |
| Profile |


| | `UNION` | `UNION ALL` |
| --- | --- | --- |
| Duplicates | **Hata deta hai** (sort/dedupe ka extra kaam) | **Rakhta hai** |
| Speed | Dheema | **Tez** |
| Kab | Unique list chahiye | Duplicates chalenge / pata hai ki duplicate nahi hain |

**Rules:** dono queries mein **columns ki ginti same** honi chahiye aur **data types compatible**. Column names **pehli query** ke use hote hain.

### 7️⃣ `INTERSECT` & `EXCEPT` (MySQL 8.0.31+; PostgreSQL / SQL Server / Oracle mein pehle se)
```sql
SELECT module FROM test_cases
INTERSECT
SELECT module FROM test_team
ORDER BY module;
```

**📤 Output:**

| module |
| --- |
| Auth |
| Billing |


```sql
SELECT module FROM test_cases
EXCEPT
SELECT module FROM test_team
ORDER BY module;
```

**📤 Output:**

| module |
| --- |
| Cart |
| Profile |


> `INTERSECT` = dono mein **common**. `EXCEPT` = pehle mein hai, doosre mein **nahi** (Oracle mein `MINUS`).

## 🧰 Useful Functions Cheat-Sheet (MySQL)

### 🔤 String
| Function | Example | Result |
| --- | --- | --- |
| `CONCAT(a, b, ...)` | `CONCAT('Login', ' ', 'Test')` | `Login Test` |
| `UPPER()` / `LOWER()` | `UPPER('qa')` | `QA` |
| `TRIM()` | `TRIM('  hi  ')` | `hi` |
| `LENGTH()` | `LENGTH('QA')` | `2` |
| `SUBSTRING(s, start, len)` | `SUBSTRING('Automation', 1, 4)` | `Auto` |
| `REPLACE(s, from, to)` | `REPLACE('a-b-c', '-', '_')` | `a_b_c` |

### 📅 Date / Time
| Function | Example | Result |
| --- | --- | --- |
| `NOW()` / `CURDATE()` | — | Abhi ka datetime / aaj ki date |
| `DATE_FORMAT(d, fmt)` | `DATE_FORMAT('2026-11-01', '%d-%m-%Y')` | `01-11-2026` |
| `DATEDIFF(a, b)` | `DATEDIFF('2026-11-10', '2026-11-01')` | `9` (days) |
| `DATE_ADD(d, INTERVAL n unit)` | `DATE_ADD('2026-11-01', INTERVAL 7 DAY)` | `2026-11-08` |
| `TIMESTAMPDIFF(unit, a, b)` | `TIMESTAMPDIFF(MINUTE, '2026-11-01 10:00:00', '2026-11-01 12:30:00')` | `150` |
| `YEAR()` / `MONTH()` / `DAY()` | `MONTH('2026-11-01')` | `11` |

### 🔢 Number
| Function | Example | Result |
| --- | --- | --- |
| `ROUND(x, n)` | `ROUND(10.567, 2)` | `10.57` |
| `CEIL()` / `FLOOR()` | `CEIL(4.2)` / `FLOOR(4.8)` | `5` / `4` |
| `ABS()` | `ABS(-7)` | `7` |
| `MOD(a, b)` | `MOD(10, 3)` | `1` |

## ⚠️ Common Mistakes
```diff
- SUM(CASE WHEN status='PASS' THEN 1 END)           -- ELSE na ho to NULL; sab NULL ho to SUM = NULL (0 nahi)
+ SUM(CASE WHEN status='PASS' THEN 1 ELSE 0 END)

- 100 * passed / total                              -- integer division: 2/3 = 0 (kuch DBs mein)
+ 100.0 * passed / total

- UNION jab duplicates chalte hain                  -- bekaar ka sorting overhead
+ UNION ALL
```

## 🎯 Practice
**Q.** Har module ka **FAIL %** nikaalo (`test_cases` + `test_executions` join karke).
<details><summary>✅ Solution</summary>

```sql
SELECT tc.module,
       COUNT(*) AS runs,
       ROUND(100.0 * SUM(CASE WHEN te.status = 'FAIL' THEN 1 ELSE 0 END) / COUNT(*), 2) AS fail_pct
FROM test_executions te
JOIN test_cases tc ON tc.test_case_id = te.test_case_id
GROUP BY tc.module
ORDER BY tc.module;
```

**📤 Output:**

| module | runs | fail_pct |
| --- | --- | --- |
| Auth | 4 | 25 |
| Billing | 3 | 66.67 |

💡 INNER JOIN use hua isliye orphan `999` aur un-run tests (105, 106) report mein nahi aaye.
</details>

## 📌 Quick Review
- `CASE` = if/else · `SUM(CASE ...)` = conditional count
- `COALESCE` NULL replace · `NULLIF` divide-by-zero guard
- `UNION` dedupe karta hai, `UNION ALL` nahi (tez)

---

<a id="l9"></a>
# 🟠 Lesson 9 — CTE (`WITH`) & Recursive CTE

> [!NOTE]
> **Is lesson ke baad tum:** Complex query ko saaf steps mein todna, window-function result ko filter karna, aur hierarchy (CEO → ... → intern) ko **recursive CTE** se nikaalna seekhoge.

## 🤔 WHY
1. Subquery ke andar subquery ke andar subquery = **padhna mushkil**.
2. [L4](#l4) yaad hai? **Window function ka result `WHERE` mein nahi chalta** → hume ek **virtual table** chahiye jisme wo result pehle se bana ho → **CTE**.

## 📖 WHAT
**CTE (Common Table Expression)** = ek **naam wali temporary result-set**, jo sirf **us ek statement** ke liye jeeti hai.

```sql
WITH cte_name AS (
    SELECT ...
)
SELECT * FROM cte_name;
```

| | CTE | Subquery | View | Temp Table |
| --- | --- | --- | --- | --- |
| Lifetime | Ek statement | Ek statement | **Permanent** (DB mein saved) | Session tak |
| Naam do? | ✅ | ❌ (alias hi) | ✅ | ✅ |
| Baar-baar reuse (same query mein)? | ✅ | ❌ | ✅ | ✅ |
| Recursion? | ✅ | ❌ | ❌ | ❌ |

## 💻 CODE + Output

### 1️⃣ Simple CTE — department average, phir compare
```sql
WITH dept_avg AS (
    SELECT department_id, AVG(salary) AS avg_sal
    FROM employees
    GROUP BY department_id
)
SELECT e.emp_name, e.salary, d.avg_sal
FROM employees e
JOIN dept_avg d ON e.department_id = d.department_id
WHERE e.salary > d.avg_sal
ORDER BY e.emp_id;
```

**📤 Output:**

| emp_name | salary | avg_sal |
| --- | --- | --- |
| Amit | 90000 | 85000 |
| Neha | 95000 | 85000 |
| Sneha | 70000 | 60000 |


> 🔵 [L7](#l7) wali correlated subquery ka **same answer**, par padhne mein zyada saaf.

### 2️⃣ Multiple CTEs (comma se jodo, `WITH` ek hi baar)
```sql
WITH run_stats AS (
    SELECT test_case_id,
           COUNT(*) AS runs,
           SUM(CASE WHEN status = 'FAIL' THEN 1 ELSE 0 END) AS fails
    FROM test_executions
    GROUP BY test_case_id
),
valid_tests AS (
    SELECT rs.test_case_id, rs.runs, rs.fails
    FROM run_stats rs
    JOIN test_cases tc ON tc.test_case_id = rs.test_case_id
)
SELECT *
FROM valid_tests
WHERE fails > 0
ORDER BY test_case_id;
```

**📤 Output:**

| test_case_id | runs | fails |
| --- | --- | --- |
| 101 | 3 | 1 |
| 103 | 2 | 1 |
| 104 | 1 | 1 |


> Step 1: har test ke runs/fails → Step 2: sirf valid tests (orphan 999 hata do) → Step 3: jinke fails > 0.

### 3️⃣ 🔁 Recursive CTE — Org chart (CEO se neeche tak)

**Recursive CTE ke 2 hisse:**

| Hissa | Kaam |
| --- | --- |
| **Anchor member** | Shuruaat ki rows (jaise CEO, jiska `manager_id IS NULL`) |
| **Recursive member** | Pichle step ki rows ko `JOIN` karke **agla level** nikaalta hai. Jab koi nayi row nahi milti → **ruk jaata hai** |

```sql
WITH RECURSIVE org AS (
    -- Anchor: CEO
    SELECT emp_id, emp_name, manager_id,
           1 AS level,
           CAST(emp_name AS CHAR(200)) AS path
    FROM employees
    WHERE manager_id IS NULL

    UNION ALL

    -- Recursive: pichle level ke reports
    SELECT e.emp_id, e.emp_name, e.manager_id,
           o.level + 1,
           CONCAT(o.path, ' > ', e.emp_name)
    FROM employees e
    JOIN org o ON e.manager_id = o.emp_id
)
SELECT level, emp_name, path
FROM org
ORDER BY level, emp_id;
```

**📤 Output:**

| level | emp_name | path |
| --- | --- | --- |
| 1 | Rohan | Rohan |
| 2 | Amit | Rohan > Amit |
| 2 | Priya | Rohan > Priya |
| 3 | Neha | Rohan > Amit > Neha |
| 3 | Karan | Rohan > Amit > Karan |
| 3 | Sneha | Rohan > Priya > Sneha |
| 3 | Vikas | Rohan > Priya > Vikas |
| 3 | Isha | Rohan > Priya > Isha |


**Kaise chala? (iteration-wise)**

| Iteration | Rows milin | Kyun |
| :-: | --- | --- |
| Anchor | Rohan | `manager_id IS NULL` |
| 1 | Amit, Priya | Inka `manager_id` = Rohan ki id (1) |
| 2 | Neha, Karan, Sneha, Vikas, Isha | Inka manager Amit/Priya |
| 3 | *(koi nahi)* | Kisi ka manager ye 5 log nahi → **recursion khatam** |

> [!WARNING]
> **MySQL gotchas:**
> 1. Keyword **`RECURSIVE`** zaroori hai (MySQL mein).
> 2. Column ka type **anchor member** se tay hota hai. `emp_name` (VARCHAR(50)) se shuru karoge to lambi `path` **"Data too long"** error degi → isliye anchor mein `CAST(emp_name AS CHAR(200))`.
> 3. Cycle (A→B→A) ho to infinite loop; MySQL default **1000 levels** pe rok deta hai (`cte_max_recursion_depth`).

### 4️⃣ Recursive se number series (calendar / test-data generate)
```sql
WITH RECURSIVE n AS (
    SELECT 1 AS x
    UNION ALL
    SELECT x + 1 FROM n WHERE x < 5
)
SELECT x FROM n;
```

**📤 Output:**

| x |
| --- |
| 1 |
| 2 |
| 3 |
| 4 |
| 5 |


## ⚠️ Common Mistakes
```diff
- WITH a AS (...), WITH b AS (...)           -- WITH dobara nahi likhte
+ WITH a AS (...), b AS (...)

- WITH org AS (... UNION ALL ... JOIN org)   -- MySQL mein RECURSIVE bhool gaye
+ WITH RECURSIVE org AS (...)

- SELECT ... FROM cte; SELECT ... FROM cte;  -- CTE sirf ek statement ke liye hai
+ Dobara chahiye → dobara WITH likho (ya View / Temp table banao)
```

## 🎯 Practice
**Q.** CTE se wo **department** nikaalo jiski **average salary sabse zyada** hai.
<details><summary>✅ Solution</summary>

```sql
WITH dept_avg AS (
    SELECT department_id, AVG(salary) AS avg_sal
    FROM employees
    GROUP BY department_id
)
SELECT d.department_name, da.avg_sal
FROM dept_avg da
JOIN departments d ON d.department_id = da.department_id
ORDER BY da.avg_sal DESC
LIMIT 1;
```

**📤 Output:**

| department_name | avg_sal |
| --- | --- |
| Management | 150000 |

</details>

## 📌 Quick Review
- CTE = naam wali temporary query (`WITH name AS (...)`)
- Window result filter karna → **CTE ya subquery zaroori**
- Recursive = Anchor + `UNION ALL` + Recursive member (MySQL: `RECURSIVE` likho)

---

<a id="l10"></a>
# 🔴 Lesson 10 — Window Functions I: `OVER`, `PARTITION BY`, ROW_NUMBER / RANK / DENSE_RANK

> [!NOTE]
> **Is lesson ke baad tum:** `GROUP BY` aur Window Function ka farak samjhaoge, **"top-N per group"**, **"Nth highest salary"**, **duplicates hatana** jaise sawal solve karoge, aur `PARTITION BY` mein galat column kabhi nahi lagaoge.

## 🤔 WHY
`GROUP BY` rows ko **sikod** deta hai — 8 employees ki 8 rows → 3 department-summary rows. Ab tum kisi **ek employee ka naam ya salary** nahi dekh sakte.

Par sawal aise bhi hote hain:
- *"Har employee dikhao, **saath mein uske department ki average salary**"* → rows bhi chahiye + group calculation bhi
- *"Har department ke **top 2 salary** wale"* → ranking **group ke andar**
- *"Har customer ka **pehla order**"*

👉 Iske liye **Window Function**: calculation hoti hai **rows ko sikodhe bina**, har row ke **bagal mein** dikhti hai.

## 📖 WHAT — Terms (pehle define)

| Term | Matlab |
| --- | --- |
| **Window Function** | Aisa function jo current row ke aas-paas ki rows ("window") pe calculation kare, **par rows ko merge na kare** |
| **`OVER ( ... )`** | Ye keyword batata hai ki "ye function window function hai" |
| **`PARTITION BY col`** | Rows ko **dibbon (groups)** mein baanto — har dibbe mein calculation **alag** hogi. (`GROUP BY` jaisa, par rows bachti hain) |
| **`ORDER BY col`** (OVER ke andar) | **Dibbe ke andar** rows ka **sequence** kya hoga |
| **Frame** | Dibbe ke andar kitni rows tak calculation (L11) |

```text
function(...)  OVER ( PARTITION BY <kiske hisaab se dibbe>   ORDER BY <dibbe ke andar kya order> )
                      └── group banata hai ──┘                └── sequence tay karta hai ──┘
```

> [!IMPORTANT]
> 🟣 **Dono ka kaam alag hai:** `PARTITION BY` = **group** banata hai · `ORDER BY` = us group ke **andar sequence** tay karta hai. (Dono optional hain — jo function chahe usi hisaab se.)

## ⚙️ HOW — `GROUP BY` vs Window (side-by-side)

### 🔻 GROUP BY → rows sikud gayi (3 rows)
```sql
SELECT department_id, AVG(salary) AS dept_avg
FROM employees
GROUP BY department_id
ORDER BY department_id;
```

**📤 Output:**

| department_id | dept_avg |
| --- | --- |
| 10 | 150000 |
| 20 | 85000 |
| 30 | 60000 |


### 🔹 Window → saari 8 rows + har row ke saath dept average
```sql
SELECT emp_name, department_id, salary,
       AVG(salary) OVER (PARTITION BY department_id) AS dept_avg,
       salary - AVG(salary) OVER (PARTITION BY department_id) AS diff_from_avg
FROM employees
ORDER BY department_id, emp_id;
```

**📤 Output:**

| emp_name | department_id | salary | dept_avg | diff_from_avg |
| --- | --- | --- | --- | --- |
| Rohan | 10 | 150000 | 150000 | 0 |
| Amit | 20 | 90000 | 85000 | 5000 |
| Neha | 20 | 95000 | 85000 | 10000 |
| Karan | 20 | 70000 | 85000 | -15000 |
| Priya | 30 | 60000 | 60000 | 0 |
| Sneha | 30 | 70000 | 60000 | 10000 |
| Vikas | 30 | 55000 | 60000 | -5000 |
| Isha | 30 | 55000 | 60000 | -5000 |


> 🔵 Ab har employee ki **apni salary** bhi dikh rahi hai **aur** uske dept ki average bhi. Ye `GROUP BY` se possible hi nahi tha.

| | `GROUP BY` | Window (`OVER`) |
| --- | --- | --- |
| Rows | **Sikud jaati hain** | **Jaisi ki taisi** |
| Individual detail | ❌ Kho jaati hai | ✅ Bachi rehti hai |
| Kab | Sirf summary chahiye | Detail **+** summary / ranking |

---

## 🏅 Ranking Functions — ROW_NUMBER vs RANK vs DENSE_RANK

Dhyan se dekho — **Karan aur Sneha dono 70000** (tie), aur **Vikas aur Isha dono 55000** (tie):

```sql
SELECT emp_name, salary,
       ROW_NUMBER() OVER (ORDER BY salary DESC, emp_id) AS row_num,
       RANK()       OVER (ORDER BY salary DESC)         AS rnk,
       DENSE_RANK() OVER (ORDER BY salary DESC)         AS dense_rnk
FROM employees
ORDER BY salary DESC, emp_id;
```

**📤 Output:**

| emp_name | salary | row_num | rnk | dense_rnk |
| --- | --- | --- | --- | --- |
| Rohan | 150000 | 1 | 1 | 1 |
| Neha | 95000 | 2 | 2 | 2 |
| Amit | 90000 | 3 | 3 | 3 |
| Karan | 70000 | 4 | 4 | 4 |
| Sneha | 70000 | 5 | 4 | 4 |
| Priya | 60000 | 6 | 6 | 5 |
| Vikas | 55000 | 7 | 7 | 6 |
| Isha | 55000 | 8 | 7 | 6 |


| Function | Tie pe kya karta hai | Tumhare example mein |
| --- | --- | --- |
| **`ROW_NUMBER()`** | Tie ho tab bhi **sabko alag number** (1,2,3,4,5…) | Karan = 4, Sneha = 5 |
| **`RANK()`** | Tie ko **same rank**, par **agla number skip** (gap) | 4, 4 → agla **6** (5 gayab) |
| **`DENSE_RANK()`** | Tie ko same rank, **agla number bina gap** ke | 4, 4 → agla **5** |

> ⚠️ `ROW_NUMBER` mein tie hone pe kaun pehle aayega **random** hota hai. Isliye **tie-breaker** lagao: `ORDER BY salary DESC, emp_id` (upar humne yehi kiya).

### 🎯 Kaunsa function choose karein?

| Requirement | Function |
| --- | :-: |
| **Exactly** top N rows (ties ki parwah nahi) | `ROW_NUMBER` |
| Top N ranks, **ties include**, rank mein **gap allowed** | `RANK` |
| Top N **distinct salary levels** (no gaps) | `DENSE_RANK` |

```mermaid
flowchart TD
    A["Ranking sawal"] --> B{"Exactly N rows chahiye?<br/>(ties ignore)"}
    B -- Haan --> RN["ROW_NUMBER"]
    B -- Nahi --> C{"Distinct values ke levels?<br/>(Nth highest salary)"}
    C -- Haan --> DR["DENSE_RANK"]
    C -- "Nahi, olympics-style<br/>(gap chalega)" --> RK["RANK"]
    style RN fill:#60a5fa,color:#000
    style DR fill:#4ade80,color:#000
    style RK fill:#facc15,color:#000
```

### 🔬 Live proof — QA department mein "Top 3"

QA ke 4 log: Sneha 70000, Priya 60000, **Vikas 55000, Isha 55000** (tie 3rd position pe).

```sql
SELECT emp_name, salary,
       ROW_NUMBER() OVER (ORDER BY salary DESC, emp_id) AS row_num,
       RANK()       OVER (ORDER BY salary DESC)         AS rnk,
       DENSE_RANK() OVER (ORDER BY salary DESC)         AS dense_rnk
FROM employees
WHERE department_id = 30
ORDER BY salary DESC, emp_id;
```

**📤 Output:**

| emp_name | salary | row_num | rnk | dense_rnk |
| --- | --- | --- | --- | --- |
| Sneha | 70000 | 1 | 1 | 1 |
| Priya | 60000 | 2 | 2 | 2 |
| Vikas | 55000 | 3 | 3 | 3 |
| Isha | 55000 | 4 | 3 | 3 |


| "Top 3" filter | Kaun aaya | Kitne log |
| --- | --- | :-: |
| `row_num <= 3` | Sneha, Priya, **Vikas** (Isha bahar — sirf tie-breaker ki wajah se!) | 3 |
| `rnk <= 3` | Sneha, Priya, Vikas, **Isha** | 4 |
| `dense_rnk <= 3` | Sneha, Priya, Vikas, **Isha** | 4 |

> 🟣 **Interview point:** Business rule "top 3 salary levels" hai to `ROW_NUMBER` **galat** hai — Isha ke saath anyay hoga.

---

## 🧱 Window result pe filter — **CTE zaroori** ([L4](#l4) yaad karo)

`rn`, `rnk` ka result **SELECT step mein bana**, `WHERE` usse pehle chalta hai → seedha `WHERE rnk <= 2` **nahi chalega**. Virtual table banao:

### 🏆 Top 2 salary **har department** mein
```sql
WITH ranked AS (
    SELECT emp_name, department_id, salary,
           DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS drnk
    FROM employees
)
SELECT department_id, emp_name, salary, drnk
FROM ranked
WHERE drnk <= 2
ORDER BY department_id, drnk, emp_name;
```

**📤 Output:**

| department_id | emp_name | salary | drnk |
| --- | --- | --- | --- |
| 10 | Rohan | 150000 | 1 |
| 20 | Neha | 95000 | 1 |
| 20 | Amit | 90000 | 2 |
| 30 | Sneha | 70000 | 1 |
| 30 | Priya | 60000 | 2 |


**Line-by-line:**
1. `WITH ranked AS (...)` → ek virtual table jisme `drnk` column ban chuka hai
2. `PARTITION BY department_id` → har department ek **alag dibba**
3. `ORDER BY salary DESC` → dibbe ke andar bada salary pehle (rank 1)
4. Bahar se `WHERE drnk <= 2` → ab `drnk` exist karta hai ✅

### 🥈 Interview Classic: **Nth Highest Salary**

**Sawal:** *"Company mein 2nd highest (distinct) salary kya hai?"*

```sql
WITH ranked AS (
    SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS drnk
    FROM employees
)
SELECT DISTINCT salary AS second_highest_salary
FROM ranked
WHERE drnk = 2;
```

**📤 Output:**

| second_highest_salary |
| --- |
| 95000 |


**Doosre tareeke (interviewer poochega "aur kaise?"):**
```sql
-- Tareeka 2: LIMIT / OFFSET
SELECT DISTINCT salary AS second_highest_salary
FROM employees
ORDER BY salary DESC
LIMIT 1 OFFSET 1;
```

**📤 Output:**

| second_highest_salary |
| --- |
| 95000 |


```sql
-- Tareeka 3: Subquery (sirf 2nd highest ke liye)
SELECT MAX(salary) AS second_highest_salary
FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);
```

**📤 Output:**

| second_highest_salary |
| --- |
| 95000 |


| Tareeka | Fayda | Limitation |
| --- | --- | --- |
| `DENSE_RANK` | **Kisi bhi N** ke liye same query, ties safe | MySQL 8+ chahiye |
| `LIMIT/OFFSET` | Chhota, purane MySQL mein bhi | Agar N-th hai hi nahi to **0 rows** (NULL nahi) |
| `MAX < MAX` | Simple, sab DB mein | Sirf 2nd ke liye; 3rd ke liye nesting badhti jaayegi |

### 🧹 Duplicates pakadna (ROW_NUMBER ka favourite use)

`users` table mein `a@x.com` 3 baar aur `b@x.com` 2 baar hai. **Pehli entry rakhni hai, baaki duplicates hain:**

```sql
WITH ranked AS (
    SELECT user_id, email,
           ROW_NUMBER() OVER (PARTITION BY email ORDER BY user_id) AS rn
    FROM users
)
SELECT user_id, email, rn,
       CASE WHEN rn = 1 THEN 'KEEP' ELSE 'DUPLICATE' END AS action
FROM ranked
ORDER BY email, rn;
```

**📤 Output:**

| user_id | email | rn | action |
| --- | --- | --- | --- |
| 1 | a@x.com | 1 | KEEP |
| 3 | a@x.com | 2 | DUPLICATE |
| 6 | a@x.com | 3 | DUPLICATE |
| 2 | b@x.com | 1 | KEEP |
| 5 | b@x.com | 2 | DUPLICATE |
| 4 | c@x.com | 1 | KEEP |


> 🏭 `rn > 1` wali rows = duplicates. Inhe pehle `SELECT` se **dekho**, phir (agar zaroori ho) delete karo → delete ka safe tarika [L12](#l12) mein.

---

## 🧠 PARTITION BY mein **kaunsa column?** — 3-Step Trick

Sabse common galti: **Unique ID** (jaise `execution_id`) pe `PARTITION BY` laga dena.

> Hum [L1](#l1) mein dekh chuke: **Unique ID** (har row alag) vs **Category ID** (repeat hoti hai).

| Step | Khud se pucho | Kaise pehchanein |
| :-: | --- | --- |
| **1** | **"Per / For each / Har [X] ka..."** — X kya hai? | Sawal ki bhasha mein hi chhupa hai |
| **2** | Kya ye column **table mein repeat hota hai?** | Repeat hota hai → ✅ yahi group column. Har baar naya → ❌ ignore |
| **3** | (Sirf LAG/LEAD/RANK ke liye) Dibbe ke andar **kis hisaab se sajana** hai? | Time/date → `ORDER BY executed_at`; salary/score → `ORDER BY salary DESC` |

| Sawal ki bhasha | Group column |
| --- | --- |
| "**Har department** ki average salary" | `department_id` |
| "**Har employee** ki pichhle mahine ki sales" | `employee_id` |
| "**Har test case** ka agla run time" | `test_case_id` |
| "**Har customer** ka pehla order" | `customer_id` |

> 🔴 `PARTITION BY execution_id` → har row ka **apna alag dibba** → ranking/LAG/LEAD sab **NULL ya 1** aayega. (Live demo L11 mein.)

---

## 🏭 Real-world (SDET)
| Use case | Pattern |
| --- | --- |
| **Har test ka latest status** (dashboard) | `ROW_NUMBER() OVER (PARTITION BY test_case_id ORDER BY executed_at DESC)` → `rn = 1` |
| Duplicate test data / duplicate bug entries pakadna | `ROW_NUMBER() ... PARTITION BY email` → `rn > 1` |
| Har module ke **top 3 slowest tests** | `DENSE_RANK() OVER (PARTITION BY module ORDER BY duration DESC)` |

## ⚠️ Common Mistakes
```diff
- WHERE ROW_NUMBER() OVER (...) = 1            -- ❌ window function WHERE mein allowed nahi
+ WITH t AS (SELECT ..., ROW_NUMBER() OVER (...) AS rn FROM ...) SELECT * FROM t WHERE rn = 1;

- PARTITION BY execution_id                    -- Unique ID → har row apna dibba
+ PARTITION BY test_case_id                    -- Category ID

- ROW_NUMBER() OVER (PARTITION BY dept)        -- ORDER BY bhool gaye → "pehli row" random
+ ROW_NUMBER() OVER (PARTITION BY dept ORDER BY salary DESC, emp_id)

- "Top 3 salaries" ke liye ROW_NUMBER          -- ties ke saath anyay
+ DENSE_RANK
```

## 🎯 Practice

**Q1.** **Har customer ka pehla order** nikaalo (`orders`: `order_id, customer_id, order_date, amount`).
> 🧠 Pehle 3-step trick lagao: "Har **customer** ka..." → `customer_id` (repeat ✅) · `order_id` ignore (unique ❌) · dibbe ke andar `ORDER BY order_date ASC`.
<details><summary>✅ Solution</summary>

```sql
WITH ranked AS (
    SELECT order_id, customer_id, order_date, amount,
           ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date ASC) AS rn
    FROM orders
)
SELECT order_id, customer_id, order_date, amount
FROM ranked
WHERE rn = 1
ORDER BY customer_id;
```

**📤 Output:**

| order_id | customer_id | order_date | amount |
| --- | --- | --- | --- |
| 1 | 201 | 2026-01-05 | 500 |
| 2 | 202 | 2026-01-07 | 300 |
| 4 | 203 | 2026-02-11 | 200 |

</details>

**Q2.** **Har test case ka latest execution** (status ke saath).
<details><summary>✅ Solution</summary>

```sql
WITH ranked AS (
    SELECT execution_id, test_case_id, status, executed_at,
           ROW_NUMBER() OVER (PARTITION BY test_case_id ORDER BY executed_at DESC) AS rn
    FROM test_executions
)
SELECT test_case_id, execution_id, status, executed_at
FROM ranked
WHERE rn = 1
ORDER BY test_case_id;
```

**📤 Output:**

| test_case_id | execution_id | status | executed_at |
| --- | --- | --- | --- |
| 101 | 3 | PASS | 2026-11-01 12:00:00 |
| 102 | 4 | PASS | 2026-11-01 10:30:00 |
| 103 | 6 | PASS | 2026-11-01 14:00:00 |
| 104 | 7 | FAIL | 2026-11-01 12:30:00 |
| 999 | 8 | PASS | 2026-11-01 13:00:00 |

💡 101 ka latest run `PASS` hai (execution 3) — matlab abhi stable hai, jabki beech mein ek FAIL tha.
</details>

## 📌 Quick Review
- Window = rows **bachti** hain, calculation bagal mein
- `PARTITION BY` = group · `ORDER BY` = group ke andar sequence
- ROW_NUMBER (unique 1,2,3) · RANK (gap) · DENSE_RANK (no gap)
- Window result filter → **CTE/subquery**
- PARTITION BY hamesha **category ID**, kabhi unique ID nahi

---

<a id="l11"></a>
# 🔴 Lesson 11 — Window Functions II: LAG / LEAD, Running Total, Frames, NTILE

> [!NOTE]
> **Is lesson ke baad tum:** Pichhli/agli row se tulna (month-over-month growth, status change), running total, moving average, aur quartile buckets nikaal paoge.

## 🤔 WHY
*"Pichhle mahine se sales kitni badhi?"*, *"Test pehle PASS tha ab FAIL kyun?"*, *"Ab tak ki total sales?"* — ye sab **"doosri row ko dekhna"** wale sawal hain. Self Join se ho sakta hai ([L6 Pattern 4](#l6)), par window se **chhota aur tez** hota hai.

## 📖 WHAT

| Function | Kaam |
| --- | --- |
| `LAG(col, offset, default)` | **Pichhli** row ki value |
| `LEAD(col, offset, default)` | **Agli** row ki value |
| `SUM/AVG/COUNT(...) OVER (... ORDER BY ...)` | **Running** (cumulative) calculation |
| `NTILE(n)` | Rows ko `n` **barabar buckets** mein baanto |
| `FIRST_VALUE / LAST_VALUE` | Dibbe ki pehli / aakhri value |

### `LAG(sales, 2, 0) OVER (ORDER BY month_number)` — parameters

| Parameter | Matlab | Is example mein |
| --- | --- | --- |
| `column_name` | **Kis column ki value** chahiye | `sales` |
| `offset` | **Kitni rows peeche** (LAG) / **aage** (LEAD) jaana hai (default **1**) | `2` → 2 rows peeche |
| `default_value` | Row **available nahi** ho (shuru/ant) to **kya return karna hai** (default `NULL`) | `0` |

> [!IMPORTANT]
> 🟣 **`OVER()` mein `ORDER BY` lagao.** "Pichhli row" ka matlab tabhi hai jab order tay ho.
> 🔧 **Correction:** Notes mein likha tha "bina ORDER BY ke LAG error deta hai". Ye **sab databases ke liye sach nahi** — SQL Server / Oracle error dete hain, jabki kuch databases (jaise PostgreSQL, MySQL) syntax allow kar dete hain par **result ka order guarantee nahi** (unpredictable). Isliye hamesha `ORDER BY` likho — safe aur interview-correct.

## 💻 CODE + Output

### 1️⃣ `LEAD` — har run ke baad **agle run ka duration**
```sql
SELECT execution_id, test_case_id, executed_at, duration_sec,
       LEAD(duration_sec) OVER (PARTITION BY test_case_id ORDER BY executed_at) AS next_duration
FROM test_executions
ORDER BY test_case_id, executed_at;
```

**📤 Output:**

| execution_id | test_case_id | executed_at | duration_sec | next_duration |
| --- | --- | --- | --- | --- |
| 1 | 101 | 2026-11-01 10:00:00 | 12 | 15 |
| 2 | 101 | 2026-11-01 11:00:00 | 15 | 10 |
| 3 | 101 | 2026-11-01 12:00:00 | 10 | NULL |
| 4 | 102 | 2026-11-01 10:30:00 | 8 | NULL |
| 5 | 103 | 2026-11-01 11:30:00 | 20 | 18 |
| 6 | 103 | 2026-11-01 14:00:00 | 18 | NULL |
| 7 | 104 | 2026-11-01 12:30:00 | 25 | NULL |
| 8 | 999 | 2026-11-01 13:00:00 | 5 | NULL |


**Teen cheezein yaad rakho:**
- `PARTITION BY test_case_id` = har test ka **alag dibba**
- `ORDER BY executed_at` = dibbe ke andar **time ka sequence**
- `LEAD(duration_sec)` = us sequence ki **agli row** ki duration

### 🔴 Ab galat tareeka — `PARTITION BY execution_id`
```sql
SELECT execution_id, test_case_id, duration_sec,
       LEAD(duration_sec) OVER (PARTITION BY execution_id ORDER BY executed_at) AS next_duration
FROM test_executions
ORDER BY execution_id;
```

**📤 Output:**

| execution_id | test_case_id | duration_sec | next_duration |
| --- | --- | --- | --- |
| 1 | 101 | 12 | NULL |
| 2 | 101 | 15 | NULL |
| 3 | 101 | 10 | NULL |
| 4 | 102 | 8 | NULL |
| 5 | 103 | 20 | NULL |
| 6 | 103 | 18 | NULL |
| 7 | 104 | 25 | NULL |
| 8 | 999 | 5 | NULL |


> 🔴 **Har jagah NULL!** Kyun? `execution_id` **unique** hai (1, 2, 3, ...), isliye SQL **8 alag-alag dibbe** banata hai, har dibbe mein **sirf 1 row**. `LEAD` agli row dhundhta hai → dibbe ki deewar aa jaati hai → **NULL**.

| Case | Dibbe | Result |
| --- | --- | --- |
| 🔴 **A:** `PARTITION BY execution_id` | 📦1 📦2 📦3 📦4 📦5 📦6 📦7 📦8 (har dibbe mein 1 row) | Sab **NULL** |
| 🟢 **B:** `PARTITION BY test_case_id` | 📦`101` (3 rows) 📦`102` (1) 📦`103` (2) 📦`104` (1) 📦`999` (1) | 101: 15, 10, NULL · 103: 18, NULL · baaki (102, 104, 999): NULL (akeli row) |

> 💡 **Isliye** [L10 ka 3-step trick](#l10): "**har test case** ka agla run" → `test_case_id` (repeat hota hai ✅), `execution_id` (unique ❌).

### 2️⃣ `LAG` — Month-over-Month sales
```sql
SELECT employee_id, month_start, sales,
       LAG(sales) OVER (PARTITION BY employee_id ORDER BY month_start) AS prev_sales,
       sales - LAG(sales) OVER (PARTITION BY employee_id ORDER BY month_start) AS change
FROM sales
ORDER BY employee_id, month_start;
```

**📤 Output:**

| employee_id | month_start | sales | prev_sales | change |
| --- | --- | --- | --- | --- |
| 1 | 2026-01-01 | 1000 | NULL | NULL |
| 1 | 2026-02-01 | 1500 | 1000 | 500 |
| 1 | 2026-03-01 | 1200 | 1500 | -300 |
| 1 | 2026-04-01 | 1800 | 1200 | 600 |
| 2 | 2026-01-01 | 800 | NULL | NULL |
| 2 | 2026-02-01 | 900 | 800 | 100 |
| 2 | 2026-03-01 | 700 | 900 | -200 |


> Har employee ke **pehle mahine** ka `prev_sales` = NULL (peeche koi row nahi).

### 3️⃣ `LAG(sales, 2, 0)` — **2 mahine peeche**, na mile to **0**
```sql
SELECT employee_id, month_start, sales,
       LAG(sales, 2, 0) OVER (PARTITION BY employee_id ORDER BY month_start) AS two_months_ago
FROM sales
ORDER BY employee_id, month_start;
```

**📤 Output:**

| employee_id | month_start | sales | two_months_ago |
| --- | --- | --- | --- |
| 1 | 2026-01-01 | 1000 | 0 |
| 1 | 2026-02-01 | 1500 | 0 |
| 1 | 2026-03-01 | 1200 | 1000 |
| 1 | 2026-04-01 | 1800 | 1500 |
| 2 | 2026-01-01 | 800 | 0 |
| 2 | 2026-02-01 | 900 | 0 |
| 2 | 2026-03-01 | 700 | 800 |


### 4️⃣ 🏭 **Regression detect** — pehle PASS tha, ab FAIL
Window result pe filter chahiye → **CTE** (L4 yaad karo):
```sql
WITH runs AS (
    SELECT execution_id, test_case_id, status, executed_at,
           LAG(status) OVER (PARTITION BY test_case_id ORDER BY executed_at) AS prev_status
    FROM test_executions
)
SELECT test_case_id, execution_id, prev_status, status AS current_status, executed_at
FROM runs
WHERE prev_status = 'PASS' AND status = 'FAIL';
```

**📤 Output:**

| test_case_id | execution_id | prev_status | current_status | executed_at |
| --- | --- | --- | --- | --- |
| 101 | 2 | PASS | FAIL | 2026-11-01 11:00:00 |


> 🏭 **Test 101 ka execution 2: PASS → FAIL** = regression. Real CI dashboards ye hi dhoondte hain.

### 5️⃣ Running Total (cumulative sum)
```sql
SELECT employee_id, month_start, sales,
       SUM(sales) OVER (PARTITION BY employee_id ORDER BY month_start) AS running_total
FROM sales
ORDER BY employee_id, month_start;
```

**📤 Output:**

| employee_id | month_start | sales | running_total |
| --- | --- | --- | --- |
| 1 | 2026-01-01 | 1000 | 1000 |
| 1 | 2026-02-01 | 1500 | 2500 |
| 1 | 2026-03-01 | 1200 | 3700 |
| 1 | 2026-04-01 | 1800 | 5500 |
| 2 | 2026-01-01 | 800 | 800 |
| 2 | 2026-02-01 | 900 | 1700 |
| 2 | 2026-03-01 | 700 | 2400 |


### 6️⃣ Moving Average (pichhli 1 row + current = 2 mahine ka average) — **Frame** ka use
```sql
SELECT employee_id, month_start, sales,
       AVG(sales) OVER (
           PARTITION BY employee_id
           ORDER BY month_start
           ROWS BETWEEN 1 PRECEDING AND CURRENT ROW
       ) AS moving_avg_2m
FROM sales
ORDER BY employee_id, month_start;
```

**📤 Output:**

| employee_id | month_start | sales | moving_avg_2m |
| --- | --- | --- | --- |
| 1 | 2026-01-01 | 1000 | 1000 |
| 1 | 2026-02-01 | 1500 | 1250 |
| 1 | 2026-03-01 | 1200 | 1350 |
| 1 | 2026-04-01 | 1800 | 1500 |
| 2 | 2026-01-01 | 800 | 800 |
| 2 | 2026-02-01 | 900 | 850 |
| 2 | 2026-03-01 | 700 | 800 |


#### 🪟 Frame kya hai?
Frame = dibbe ke andar **current row ke aas-paas ki rows ka hissa** jo calculation mein jaayega.

| Frame | Matlab |
| --- | --- |
| `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` | Dibbe ki shuruaat se current row tak (**running total**) |
| `ROWS BETWEEN 1 PRECEDING AND CURRENT ROW` | Pichhli 1 + current (**moving avg of 2**) |
| `ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING` | Pichhli + current + agli (3 ka window) |
| `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING` | Poora dibba |

> [!WARNING]
> **Default frame ka trap:** Jab `ORDER BY` likha ho aur frame nahi likha, default = `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`. `RANGE` mein **same value wali rows (ties) ek saath count** hoti hain → running total mein tie pe **same number** aa sakta hai. Exact row-by-row chahiye to **`ROWS`** likho.
> Isi wajah se **`LAST_VALUE`** bina frame ke "current row ki hi value" de deta hai → uske saath `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING` zaroor lagao.

### 7️⃣ `NTILE` — salary ke 4 barabar buckets (quartiles)
```sql
SELECT emp_name, salary,
       NTILE(4) OVER (ORDER BY salary DESC, emp_id) AS quartile
FROM employees
ORDER BY salary DESC, emp_id;
```

**📤 Output:**

| emp_name | salary | quartile |
| --- | --- | --- |
| Rohan | 150000 | 1 |
| Neha | 95000 | 1 |
| Amit | 90000 | 2 |
| Karan | 70000 | 2 |
| Sneha | 70000 | 3 |
| Priya | 60000 | 3 |
| Vikas | 55000 | 4 |
| Isha | 55000 | 4 |


### 8️⃣ `FIRST_VALUE` — har department ka **top earner** har row ke saath
```sql
SELECT emp_name, department_id, salary,
       FIRST_VALUE(emp_name) OVER (PARTITION BY department_id ORDER BY salary DESC, emp_id) AS top_earner
FROM employees
ORDER BY department_id, salary DESC, emp_id;
```

**📤 Output:**

| emp_name | department_id | salary | top_earner |
| --- | --- | --- | --- |
| Rohan | 10 | 150000 | Rohan |
| Neha | 20 | 95000 | Neha |
| Amit | 20 | 90000 | Neha |
| Karan | 20 | 70000 | Neha |
| Sneha | 30 | 70000 | Sneha |
| Priya | 30 | 60000 | Sneha |
| Vikas | 30 | 55000 | Sneha |
| Isha | 30 | 55000 | Sneha |


## 🧾 Window Functions ki poori list (yaad rakhne ke liye)

| Category | Functions |
| --- | --- |
| 🏅 Ranking | `ROW_NUMBER`, `RANK`, `DENSE_RANK`, `NTILE`, `PERCENT_RANK` |
| ↔️ Value (row-relative) | `LAG`, `LEAD`, `FIRST_VALUE`, `LAST_VALUE`, `NTH_VALUE` |
| ➕ Aggregate as window | `SUM`, `AVG`, `COUNT`, `MIN`, `MAX` + `OVER(...)` |

## ⚠️ Common Mistakes
```diff
- LAG(x) OVER (PARTITION BY id_unique ORDER BY t)   -- har row akeli → hamesha NULL
+ LAG(x) OVER (PARTITION BY category_id ORDER BY t)

- LAG(x) OVER (PARTITION BY k)                      -- ORDER BY nahi → "pichhli" ka matlab hi nahi
+ LAG(x) OVER (PARTITION BY k ORDER BY t)

- WHERE LAG(status) OVER (...) = 'PASS'            -- ❌ window WHERE mein nahi
+ WITH t AS (SELECT ..., LAG(status) OVER (...) AS prev FROM ...) SELECT * FROM t WHERE prev = 'PASS';

- LAST_VALUE(x) OVER (ORDER BY t)                   -- default frame → current row hi milti hai
+ LAST_VALUE(x) OVER (ORDER BY t ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING)
```

## 🎯 Practice

**Q1.** Har employee ka **month-over-month growth %** nikaalo (`sales` table).
<details><summary>✅ Solution</summary>

```sql
WITH m AS (
    SELECT employee_id, month_start, sales,
           LAG(sales) OVER (PARTITION BY employee_id ORDER BY month_start) AS prev_sales
    FROM sales
)
SELECT employee_id, month_start, sales, prev_sales,
       ROUND(100.0 * (sales - prev_sales) / prev_sales, 2) AS growth_pct
FROM m
WHERE prev_sales IS NOT NULL
ORDER BY employee_id, month_start;
```

**📤 Output:**

| employee_id | month_start | sales | prev_sales | growth_pct |
| --- | --- | --- | --- | --- |
| 1 | 2026-02-01 | 1500 | 1000 | 50 |
| 1 | 2026-03-01 | 1200 | 1500 | -20 |
| 1 | 2026-04-01 | 1800 | 1200 | 50 |
| 2 | 2026-02-01 | 900 | 800 | 12.5 |
| 2 | 2026-03-01 | 700 | 900 | -22.22 |

💡 Pehle mahine (`prev_sales IS NULL`) ko hata diya — wahan growth ka matlab nahi.
</details>

**Q2.** Har test case ka **pehla aur aakhri** execution time ek hi row mein (hint: `MIN`/`MAX` GROUP BY se bhi ho sakta hai — dono tareeke socho).
<details><summary>✅ Solution</summary>

```sql
SELECT test_case_id,
       MIN(executed_at) AS first_run,
       MAX(executed_at) AS last_run
FROM test_executions
GROUP BY test_case_id
ORDER BY test_case_id;
```

**📤 Output:**

| test_case_id | first_run | last_run |
| --- | --- | --- |
| 101 | 2026-11-01 10:00:00 | 2026-11-01 12:00:00 |
| 102 | 2026-11-01 10:30:00 | 2026-11-01 10:30:00 |
| 103 | 2026-11-01 11:30:00 | 2026-11-01 14:00:00 |
| 104 | 2026-11-01 12:30:00 | 2026-11-01 12:30:00 |
| 999 | 2026-11-01 13:00:00 | 2026-11-01 13:00:00 |

💡 Jab **sirf summary** chahiye → `GROUP BY` simple. Jab **poori row ka detail** (jaise us run ka status) bhi chahiye → window (`ROW_NUMBER`).
</details>

## 📌 Quick Review
- `LAG` = pichhli · `LEAD` = agli · `(col, offset, default)`
- `PARTITION BY` = group · `ORDER BY` = sequence → **dono alag kaam**
- Running total = `SUM() OVER (... ORDER BY ...)` · Frame = `ROWS BETWEEN ...`
- Window result pe filter → **CTE**

---

<a id="l12"></a>
# 🟡 Lesson 12 — INSERT / UPDATE / DELETE, Transactions & Safe QA Practice

> [!NOTE]
> **Is lesson ke baad tum:** Data ko safely insert/update/delete karoge, `INSERT ... VALUES` vs `INSERT ... SELECT` ka farak bataoge, transaction ka `ROLLBACK` use karoge, aur **shared QA database mein khud ko (aur team ko) bachaoge**.

## 🤔 WHY
SDET ko test data **banana** (setup), **badalna**, aur test ke baad **saaf karna** (cleanup) padta hai. Ek galat `DELETE` poori team ka test environment tod sakta hai.

## 📖 WHAT

| Command | Kaam | Syntax |
| --- | --- | --- |
| `INSERT` | Nayi row(s) daalna | `INSERT INTO t (c1, c2) VALUES (v1, v2);` |
| `UPDATE` | Maujooda rows badalna | `UPDATE t SET c1 = v WHERE ...;` |
| `DELETE` | Rows hatana | `DELETE FROM t WHERE ...;` |

### 🆚 `INSERT ... VALUES` vs `INSERT ... SELECT`

`VALUES` keyword har insert mein kyun nahi hota? Kyunki insert ke **2 alag syntax** hain, jo is pe depend karte hain ki **data aa kahan se raha hai**:

| Syntax | Kab |
| --- | --- |
| `INSERT INTO ... VALUES (...)` | Tum **khud haath se** nayi value likh ke (hard-code) daal rahe ho |
| `INSERT INTO ... SELECT ...` | Data **kisi doosri table ki query (SELECT) se seedha copy** ho ke aa raha hai |

```sql
-- Failed runs ko ek archive table mein copy karo
CREATE TABLE failed_archive (
    execution_id INT,
    test_case_id INT,
    executed_at  DATETIME
);

INSERT INTO failed_archive (execution_id, test_case_id, executed_at)
SELECT execution_id, test_case_id, executed_at
FROM test_executions
WHERE status = 'FAIL';

SELECT * FROM failed_archive ORDER BY execution_id;
```

**📤 Output:**

| execution_id | test_case_id | executed_at |
| --- | --- | --- |
| 2 | 101 | 2026-11-01 11:00:00 |
| 5 | 103 | 2026-11-01 11:30:00 |
| 7 | 104 | 2026-11-01 12:30:00 |


> 🔵 Yahan `VALUES` nahi likha, kyunki values `SELECT` se aa rahi hain.

## 💻 UPDATE — pehle SELECT, phir UPDATE

> [!TIP]
> 🟢 **Safe habit:** UPDATE/DELETE likhne se pehle **wahi `WHERE` laga ke `SELECT` chalao** — dekho kitni rows aayengi. Number sahi lage tabhi UPDATE.

```sql
-- Execution 5 FAIL hua tha par defect log nahi hua; ab defect 5003 link karo
UPDATE test_executions
SET defect_id = 5003
WHERE execution_id = 5;

SELECT execution_id, status, defect_id
FROM test_executions
WHERE status = 'FAIL'
ORDER BY execution_id;
```

**📤 Output:**

| execution_id | status | defect_id |
| --- | --- | --- |
| 2 | FAIL | 5001 |
| 5 | FAIL | 5003 |
| 7 | FAIL | 5002 |


## 🧹 Duplicates delete karna (L10 ka `ROW_NUMBER` yaad hai?)

```sql
DELETE FROM users
WHERE user_id IN (
    SELECT user_id
    FROM (
        SELECT user_id,
               ROW_NUMBER() OVER (PARTITION BY email ORDER BY user_id) AS rn
        FROM users
    ) t
    WHERE rn > 1
);

SELECT * FROM users ORDER BY user_id;
```

**📤 Output:**

| user_id | email |
| --- | --- |
| 1 | a@x.com |
| 2 | b@x.com |
| 4 | c@x.com |


> [!NOTE]
> MySQL mein **seedha** us hi table se `DELETE ... WHERE id IN (SELECT ... FROM same_table)` karoge to error aati hai (*"You can't specify target table for update in FROM clause"*). Isliye subquery ko ek **extra derived table `t`** mein lapeta (upar `FROM (...) t`) — ye standard workaround hai.

## 🔄 Transactions — "sab ya kuch nahi"

**Transaction** = SQL statements ka ek **group** jo ya to **poora hota hai (`COMMIT`)** ya **poora undo (`ROLLBACK`)**.

| Command | Kaam |
| --- | --- |
| `BEGIN` / `START TRANSACTION` | Transaction shuru |
| `COMMIT` | Changes **permanent** save |
| `ROLLBACK` | Changes **undo** (jaise kuch hua hi nahi) |
| `SAVEPOINT name` / `ROLLBACK TO name` | Beech ke ek point tak wapas |

```sql
BEGIN;
UPDATE employees SET salary = 0 WHERE department_id = 30;   -- galti se poore QA dept ki salary 0!
ROLLBACK;                                                    -- undo

SELECT emp_name, salary FROM employees WHERE department_id = 30 ORDER BY emp_id;
```

**📤 Output:**

| emp_name | salary |
| --- | --- |
| Priya | 60000 |
| Sneha | 70000 |
| Vikas | 55000 |
| Isha | 55000 |


> 🟢 ROLLBACK ne sab wapas kar diya. **Isi liye test data ke saath transaction + rollback** ek powerful strategy hai (L15 mein pytest fixture dekhoge).

### 🧪 ACID — Transaction ki 4 guarantee (Interview ⭐)

| Letter | Naam | Matlab | 🏭 Example |
| :-: | --- | --- | --- |
| **A** | **Atomicity** | Poora ya kuch nahi | Paisa kata **aur** order bana — dono ya dono nahi |
| **C** | **Consistency** | Rules (constraints) kabhi nahi tootte | Negative balance nahi ban sakta |
| **I** | **Isolation** | Ek transaction doosre ko beech mein disturb nahi karta | Do tests ek hi row ko ek saath update karein to alag-alag dikhein |
| **D** | **Durability** | `COMMIT` ke baad data crash mein bhi safe | Server restart ke baad bhi order mojood |

### Isolation level — kaunsi galti allow? (Interview)

| Problem | Matlab |
| --- | --- |
| **Dirty read** | Doosre ka **uncommitted** data padh liya |
| **Non-repeatable read** | Ek hi transaction mein ek row **2 baar padhi, value alag** aayi |
| **Phantom read** | Ek hi transaction mein query 2 baar chalayi, **nayi rows** aa gayin |

| Level | Dirty | Non-repeatable | Phantom |
| --- | :-: | :-: | :-: |
| READ UNCOMMITTED | ⚠️ Possible | ⚠️ | ⚠️ |
| READ COMMITTED | ✅ Nahi | ⚠️ | ⚠️ |
| REPEATABLE READ (**MySQL InnoDB default**) | ✅ | ✅ | ⚠️ Standard mein possible (InnoDB zyadatar roak deta hai) |
| SERIALIZABLE | ✅ | ✅ | ✅ |

## 🗑️ DELETE vs TRUNCATE vs DROP

| | `DELETE` | `TRUNCATE` | `DROP` |
| --- | --- | --- | --- |
| Type | DML | DDL | DDL |
| `WHERE` laga sakte? | ✅ | ❌ | ❌ |
| Kya hatata hai | Chuni hui rows | **Saari rows** (table structure rahta hai) | **Poori table** (structure bhi gaya) |
| Rollback | ✅ (transaction mein) | ❌ MySQL mein (implicit commit)* | ❌ |
| Speed | Dheema (row by row) | Tez | Tez |
| AUTO_INCREMENT reset | ❌ | ✅ | — |

*PostgreSQL mein TRUNCATE transactional hota hai; MySQL mein nahi.

## 🛡️ 🏭 Shared QA Database — Safe Practice (⭐ SDET ke liye)

> [!CAUTION]
> **Shared QA database mein random `DELETE` / `UPDATE` mat chalao.** Doosre testers, devs, aur automation runs usi data pe chal rahe hote hain.

| ✅ Karo | ❌ Mat karo |
| --- | --- |
| Test data ko **uniquely identify** karo (jaise `email = 'qa_auto_<uuid>@test.com'`, ya prefix `AUTO_`) | `DELETE FROM users;` / `UPDATE ... ` bina `WHERE` |
| **Cleanup sirf apne banaye test records** pe karo (apne unique tag se) | "Sab purana data saaf kar do" |
| **Transaction + rollback strategy** samjho (test ke andar insert, aakhir mein rollback) | Autocommit on rakh ke bina soche delete |
| Pehle wahi `WHERE` ke saath **`SELECT COUNT(*)`** chalao, phir DML | Production data pe seedha DML |
| Chhote batch mein, `LIMIT` ke saath (`DELETE ... LIMIT 100`) | Lakho rows ek saath |
| MySQL mein `SET sql_safe_updates = 1;` on rakho (bina key-`WHERE` ke UPDATE/DELETE block) | Safe mode off |

### 🔁 Idempotent test data (baar-baar chalane pe bhi same)
```sql
-- MySQL: nayi row daalo, ya pehle se hai to update kar do
INSERT INTO users (user_id, email)
VALUES (900, 'qa_auto_900@test.com')
ON DUPLICATE KEY UPDATE email = VALUES(email);
-- (PostgreSQL / SQLite mein: INSERT ... ON CONFLICT (user_id) DO UPDATE ...)
```

## ⚠️ Common Mistakes
```diff
- UPDATE employees SET salary = 0;                -- WHERE bhool gaye → SAARI rows
+ UPDATE employees SET salary = 0 WHERE emp_id = 7;

- DELETE FROM users WHERE email LIKE '%test%';    -- shared DB, doosron ka data bhi udega
+ DELETE FROM users WHERE email LIKE 'qa_auto_%' AND created_by = 'my_framework';

- INSERT INTO t VALUES (1, 'x');                  -- columns ka naam nahi; schema badla to toot jayega
+ INSERT INTO t (id, name) VALUES (1, 'x');

- TRUNCATE ke baad ROLLBACK ki ummeed (MySQL)    -- hota hi nahi
```

## 🎯 Practice
**Q.** `employees` mein **Vikas** ki salary 10% badhao — **pehle safe check, phir update, phir verify** (tino steps).
<details><summary>✅ Solution</summary>

```sql
-- 1) Pehle dekho kitni rows hongi
SELECT emp_id, emp_name, salary FROM employees WHERE emp_name = 'Vikas';

-- 2) Update (unique key se, sabse safe)
UPDATE employees SET salary = salary * 1.10 WHERE emp_id = 7;

-- 3) Verify
SELECT emp_id, emp_name, salary FROM employees WHERE emp_id = 7;
```

**📤 Output:**

| emp_id | emp_name | salary |
| --- | --- | --- |
| 7 | Vikas | 60500 |

💡 Name ke bajaye **`emp_id` (PK)** se update karna sabse safe hai — name duplicate ho sakta hai.
</details>

## 📌 Quick Review
- `INSERT ... VALUES` (haath se) vs `INSERT ... SELECT` (query se)
- DML se pehle `SELECT`; transaction mein kaam; `ROLLBACK` bachata hai
- Shared DB mein sirf **apna uniquely-tagged data** touch karo

---

<a id="l13"></a>
# 🟡 Lesson 13 — DDL, Constraints & Normalization

> [!NOTE]
> **Is lesson ke baad tum:** Table design padh paoge, constraints ka kaam bataoge, aur DB-level bugs (missing FK, missing NOT NULL) pehchaan paoge.

## 🤔 WHY
Bug sirf UI/API mein nahi hote — **DB design mein bhi**. Agar `test_executions.test_case_id` pe **Foreign Key** hota, to hamare data mein **orphan `999`** ban hi nahi sakta tha. QA ko ye pakadna aana chahiye.

## 📖 WHAT — DDL commands

| Command | Kaam | Example |
| --- | --- | --- |
| `CREATE TABLE` | Nayi table | `CREATE TABLE t (...)` |
| `ALTER TABLE` | Structure badalna | `ALTER TABLE t ADD COLUMN c INT;` |
| `DROP TABLE` | Table hata do | `DROP TABLE t;` |
| `TRUNCATE TABLE` | Saari rows saaf, structure rahe | `TRUNCATE TABLE t;` |

### 🔒 Constraints — Database ke rules

| Constraint | Rule | Violation pe kya hota hai (MySQL) |
| --- | --- | --- |
| `PRIMARY KEY` | Unique + NOT NULL | `ERROR 1062: Duplicate entry '101' for key 'test_cases.PRIMARY'` |
| `FOREIGN KEY` | Value parent table mein **honi hi chahiye** | `ERROR 1452: Cannot add or update a child row: a foreign key constraint fails` |
| `UNIQUE` | Duplicate nahi (NULL allowed) | `ERROR 1062: Duplicate entry ...` |
| `NOT NULL` | NULL nahi | `ERROR 1048: Column 'title' cannot be null` |
| `CHECK` | Condition sach honi chahiye | `ERROR 3819: Check constraint '...' is violated` |
| `DEFAULT` | Value na do to ye default | — |

```sql
CREATE TABLE defects (
    defect_id    INT AUTO_INCREMENT PRIMARY KEY,
    title        VARCHAR(100) NOT NULL,
    severity     VARCHAR(10)  NOT NULL DEFAULT 'MEDIUM',
    test_case_id INT,
    reported_on  DATE         NOT NULL,
    CONSTRAINT chk_severity CHECK (severity IN ('LOW','MEDIUM','HIGH','CRITICAL')),
    CONSTRAINT fk_defect_tc FOREIGN KEY (test_case_id)
        REFERENCES test_cases(test_case_id)
        ON DELETE SET NULL
);
```

**Line-by-line:**
1. `AUTO_INCREMENT PRIMARY KEY` → DB khud 1, 2, 3... number deta hai
2. `NOT NULL DEFAULT 'MEDIUM'` → value na do to `'MEDIUM'`, aur NULL kabhi nahi
3. `CHECK (...)` → sirf 4 allowed severities
4. `FOREIGN KEY ... REFERENCES test_cases` → `test_case_id` **test_cases mein exist** karna chahiye
5. `ON DELETE SET NULL` → parent test case delete ho to yahan `NULL` ho jaaye

| FK `ON DELETE` option | Parent delete hone pe |
| --- | --- |
| `RESTRICT` / `NO ACTION` (default) | Delete **rok do** (child hai to) |
| `CASCADE` | Child rows bhi **delete** |
| `SET NULL` | Child ka FK column **NULL** |

### ✏️ ALTER TABLE ke common kaam
```sql
ALTER TABLE defects ADD COLUMN assigned_to VARCHAR(50);          -- column jodna
ALTER TABLE defects MODIFY COLUMN title VARCHAR(200) NOT NULL;   -- type/size badalna (MySQL)
ALTER TABLE defects DROP COLUMN assigned_to;                     -- column hatana
ALTER TABLE defects ADD CONSTRAINT uq_title UNIQUE (title);      -- constraint jodna
```

### 🔤 Common Data Types (MySQL)

| Type | Kab |
| --- | --- |
| `INT`, `BIGINT` | Poore numbers (`BIGINT` bade IDs ke liye) |
| `DECIMAL(10,2)` | **Paisa/exact numbers** (10 digits total, 2 decimal) — `FLOAT` paise ke liye mat use karo (rounding error) |
| `VARCHAR(n)` | Variable-length text (max n) |
| `TEXT` | Lamba text |
| `DATE` / `DATETIME` / `TIMESTAMP` | Date / date+time / auto-timezone-aware time |
| `BOOLEAN` (`TINYINT(1)`) | True/False |
| `JSON` | JSON document |

## 🧬 Normalization — duplicate data ko kaise hatayein

**Normalization** = data ko aise tables mein todna ki **duplicate kam ho** aur **update karte waqt galti na ho**.

**Kharab design (ek hi table mein sab):**

| run_id | tests_run | module | module_owner |
| --- | --- | --- | --- |
| 1 | 101, 102 | Auth | Amit |
| 2 | 103 | Billing | Priya |
| 3 | 101 | Auth | Amit |

| Normal Form | Rule | Upar kya galat hai | Fix |
| :-: | --- | --- | --- |
| **1NF** | Har cell mein **ek hi (atomic) value** | `tests_run = '101, 102'` (2 values ek cell mein) | Har test ki alag row |
| **2NF** | 1NF + **partial dependency nahi** (composite key ke sirf ek hisse pe depend karna) | Composite key (`run_id`, `test_id`) ho aur `module` sirf `test_id` pe depend kare | `test_cases` table alag |
| **3NF** | 2NF + **transitive dependency nahi** (non-key → non-key) | `module_owner` actually `module` pe depend karta hai, key pe nahi | `modules(module, owner)` table alag |

> 🟣 **Ek line mein yaad rakho:** *"Har non-key column depend kare — **the key, the whole key, and nothing but the key**."*

| | Normalized | Denormalized |
| --- | --- | --- |
| Duplicate data | Kam | Zyada |
| Update | Ek jagah | Kai jagah (galti ka chance) |
| Read speed | JOIN chahiye (thoda dheema) | Tez (reports/analytics ke liye) |

## 🧩 Database ke aur objects (Interview basics)

| Object | Kya hai | 🏭 QA relevance |
| --- | --- | --- |
| **View** | Saved `SELECT` query — **virtual table** | Complex report ko simple table jaisa dikhane ke liye; **security** (sirf kuch columns expose) |
| **Stored Procedure** | DB mein saved **SQL ka program** (parameters, loops, if-else) | Business logic test karna (input → output / DB state) |
| **Function** | Ek value return karne wala saved logic | `SELECT my_func(col)` |
| **Trigger** | Kisi event (INSERT/UPDATE/DELETE) pe **apne aap chalne wala** code | Audit log banta hai? Verify karo |
| **Index** | Fast lookup structure | [L14](#l14) |

```sql
CREATE VIEW v_failed_runs AS
SELECT te.execution_id, tc.test_case_name, tc.module, te.executed_at
FROM test_executions te
JOIN test_cases tc ON tc.test_case_id = te.test_case_id
WHERE te.status = 'FAIL';

SELECT * FROM v_failed_runs ORDER BY execution_id;
```

**📤 Output:**

| execution_id | test_case_name | module | executed_at |
| --- | --- | --- | --- |
| 2 | Login Test | Auth | 2026-11-01 11:00:00 |
| 5 | Payment Test | Billing | 2026-11-01 11:30:00 |
| 7 | Invoice Test | Billing | 2026-11-01 12:30:00 |


## ⚠️ Common Mistakes
```diff
- FLOAT/DOUBLE se paisa store karna            -- 0.1 + 0.2 = 0.30000000000000004
+ DECIMAL(10,2)

- FK constraint nahi lagaya "kaam chal jayega"  -- orphan data (jaise execution 999)
+ FOREIGN KEY lagao

- Ek column mein comma-separated values        -- 1NF toot gayi, search/JOIN mushkil
+ Alag table / alag rows
```

## 🏭 Real-world: "DB constraints ko test kaise karein?"
| Test (negative) | Expected |
| --- | --- |
| Duplicate PK / UNIQUE insert | `Duplicate entry` error |
| NOT NULL column mein NULL | `cannot be null` error |
| Invalid FK value insert | FK constraint error |
| Parent delete jab child hai | `ON DELETE` rule ke hisaab se |
| `CHECK` ke bahar value | Check violation |

## 📌 Quick Review
- Constraints = DB ke rules (PK, FK, UNIQUE, NOT NULL, CHECK, DEFAULT)
- Normalization = "the key, the whole key, nothing but the key"
- View = saved query; Trigger = event pe auto code

---

<a id="l14"></a>
# 🔴 Lesson 14 — Indexes & Query Performance

> [!NOTE]
> **Is lesson ke baad tum:** Index ka kaam, clustered vs non-clustered farak, **4 golden rules**, SARGable queries, aur `EXPLAIN` padhna samjhaoge.

## 🤔 WHY
10 rows mein kuch bhi fast hai. **1 crore rows** mein bina index ke `WHERE email = 'x'` poori table **ek-ek row scan** karta hai (**Full Table Scan**) → seconds/minutes. Index ke saath → **milliseconds**.

> 📖 **Analogy:** Kitaab ke peeche ka **index** — "Normalization" ka page number dekho aur seedha wahan jao, 500 pages palatne ki zaroorat nahi.

## 📖 WHAT

**Index** = ek alag **sorted data structure** (usually **B-Tree**) jo column(s) ki values ko unki row-location ke saath rakhta hai.

| | **Clustered Index** | **Non-Clustered (Secondary) Index** |
| --- | --- | --- |
| Kya hai | **Table ka data khud** isi order mein stored | Alag structure jisme **pointer** hota hai asli row ka |
| Kitne ek table mein | **Sirf 1** | Kai (4–5 sensible) |
| MySQL InnoDB mein | **Primary Key** hi clustered index hai | `CREATE INDEX ...` se bane |
| Analogy | Dictionary (words khud sorted) | Kitaab ka peeche wala index |

Doosre index types: **UNIQUE index** (duplicate roke), **Composite index** (kai columns ka), **Covering index** (query ko table tak jaana hi nahi padta, index mein hi sab columns mil gaye).

## ⚙️ HOW — Index banana aur check karna

```sql
-- Single column index
CREATE INDEX idx_exec_testcase ON test_executions (test_case_id);

-- Composite index (order matters!)
CREATE INDEX idx_emp_dept_salary ON employees (department_id, salary);

-- Index dekhna / hatana
SHOW INDEX FROM test_executions;
DROP INDEX idx_exec_testcase ON test_executions;
```

### 🔍 `EXPLAIN` — query kaise chalegi?
```sql
EXPLAIN SELECT * FROM test_executions WHERE test_case_id = 101;
```

*(Illustrative MySQL output — values sirf samajhne ke liye)*

| Case | `type` | `key` | `rows` | Matlab |
| --- | --- | --- | --- | --- |
| 🔴 **Index se pehle** | `ALL` | `NULL` | ~1,000,000 | **Full table scan** |
| 🟢 **Index ke baad** | `ref` | `idx_exec_testcase` | ~3 | Index se seedha pahunch gaya |

**`type` column (best → worst):** `const` → `eq_ref` → `ref` → `range` → `index` → **`ALL`** (full scan = ❌).

## 🏆 Production aur Interview ke liye 4 Golden Rules

### 1️⃣ `WHERE`, `JOIN`, `ORDER BY` wale columns pe index lagao
Jo columns baar-baar `WHERE` condition ya `JOIN ... ON` mein aate hain, un pe **Non-Clustered Index** sabse zyada faayda deta hai.

### 2️⃣ **High Cardinality** wale columns chuno
**Cardinality** = column mein **kitni alag-alag values** hain.

| Column | Cardinality | Index faayda? |
| --- | :-: | :-: |
| `email`, `phone`, `user_id` | **High** (lagbhag sab alag) | ✅ Bahut |
| `gender`, `is_active` (0/1), `status` (PASS/FAIL) | **Low** (2–3 values) | ❌ Akele index ka faayda nahi |

### 3️⃣ Composite Index mein **column ka order** sochke rakho
**Equality (`=`) wale column pehle, Range (`>`, `<`, `BETWEEN`) wale baad mein.**

```sql
WHERE department = 'QA' AND salary > 60000
```
✅ Index **`(department, salary)`** — ❌ `(salary, department)` nahi.

**Left-most prefix rule:** Index `(A, B, C)` in cases mein kaam karega:

| Query filter | Index use hoga? |
| --- | :-: |
| `WHERE A = ?` | ✅ |
| `WHERE A = ? AND B = ?` | ✅ |
| `WHERE A = ? AND B = ? AND C = ?` | ✅ |
| `WHERE B = ?` (A skip) | ❌ |
| `WHERE A = ? AND C = ?` | ⚠️ Sirf A tak |

### 4️⃣ Index wale column pe **function mat lagao** (SARGable queries)

**SARGable** = **S**earch **ARG**ument **able** — aisi query jisme index use ho sake.

```diff
- WHERE YEAR(created_at) = 2026                        -- column pe function → index band
- WHERE LOWER(email) = 'abc@gmail.com'                  -- same problem
+ WHERE created_at >= '2026-01-01' AND created_at < '2027-01-01'   -- ✅ index full speed
+ WHERE email = 'abc@gmail.com'                         -- ✅ (collation case-insensitive ho to)
```

**Aur bhi index-killers:**
```diff
- WHERE name LIKE '%abc'            -- shuru mein wildcard → index nahi
+ WHERE name LIKE 'abc%'            -- ✅ prefix search → index chalega

- WHERE varchar_col = 12345         -- type mismatch (implicit conversion) → index band
+ WHERE varchar_col = '12345'

- WHERE salary + 1000 > 50000       -- column pe calculation
+ WHERE salary > 49000
```

## ⚖️ Index ki **keemat** (Trade-off)

| Faayda | Nuksaan |
| --- | --- |
| `SELECT` / `JOIN` / `ORDER BY` **tez** | `INSERT` / `UPDATE` / `DELETE` **dheeme** (index bhi update hota hai) |
| | Extra **storage** |

> 🟣 **Interview:** *"Har column pe index kyun nahi lagate?"* → Write slow hota hai, storage badhta hai, aur low-cardinality pe faayda hi nahi. **Sirf query patterns ke hisaab se** lagao.

## 🏭 Real-world (SDET)
- Performance testing mein **slow query log** dekhna → `EXPLAIN` → missing index pakadna
- **Test data volume**: 10 rows pe sab fast dikhta hai; 10 lakh rows pe slow query pakdi jaati hai — isliye perf environment mein realistic volume chahiye
- Bug report likhna: *"`GET /orders?email=` 4 sec leta hai — `orders.email` pe index nahi, `EXPLAIN` mein `type=ALL`"*

## 🎯 Practice
**Q.** Is query ko **SARGable** banao: `SELECT * FROM test_executions WHERE DATE(executed_at) = '2026-11-01'`
<details><summary>✅ Solution</summary>

```sql
SELECT *
FROM test_executions
WHERE executed_at >= '2026-11-01'
  AND executed_at <  '2026-11-02';
```
💡 Column ko bina chhue, **range** mein badal diya → `executed_at` pe index use ho sakta hai.
</details>

## 📌 Quick Review
- Index = sorted structure (B-Tree) → full scan se bachata hai
- Clustered = table khud (1) · Non-clustered = alag pointer structure (kai)
- **WHERE/JOIN/ORDER BY + high cardinality + composite order (= pehle, range baad mein) + column pe function nahi**
- Index = reads tez, writes dheeme

---

<a id="l15"></a>
# 🟣 Lesson 15 — SQL for SDET: DB Validation + Python / pytest

> [!NOTE]
> **Is lesson ke baad tum:** Apne automation framework mein **DB validation** kaise jodte ho, aur data-quality checks ka ek ready-made toolkit tumhare paas hoga.

## 🤔 WHY
UI/API test "pass" dikhata hai, par **DB mein galat data** gaya ho sakta hai (UI ne success dikhaya par row save nahi hui; duplicate bani; galat amount gaya). **DB validation = test ki asli sachchai.**

## 📖 WHAT — SDET ke SQL use-cases

| Use-case | Kaise |
| --- | --- |
| **UI/API → DB verify** | Action ke baad `SELECT` se row/field check |
| **Test data setup** | `INSERT` / fixtures |
| **Cleanup** | Apne tagged data ka `DELETE` / transaction rollback |
| **Data-quality checks** | Duplicates, orphans, NULLs, business-rule violations |
| **Reconciliation** | Migration/ETL ke baad source vs target match |
| **Debugging / RCA** | Failure ke peeche ka data dhundna |

## 💻 CODE + Output — Data Quality Toolkit

### ✅ Check 1 — Duplicates
```sql
SELECT email, COUNT(*) AS occurrences
FROM users
GROUP BY email
HAVING COUNT(*) > 1
ORDER BY occurrences DESC, email;
```

**📤 Output:**

| email | occurrences |
| --- | --- |
| a@x.com | 3 |
| b@x.com | 2 |


### ✅ Check 2 — Orphan records
```sql
SELECT te.execution_id, te.test_case_id
FROM test_executions te
WHERE NOT EXISTS (SELECT 1 FROM test_cases tc WHERE tc.test_case_id = te.test_case_id);
```

**📤 Output:**

| execution_id | test_case_id |
| --- | --- |
| 8 | 999 |


### ✅ Check 3 — Business-rule violation (FAIL par defect zaroor hona chahiye)
```sql
SELECT execution_id, test_case_id, status, defect_id
FROM test_executions
WHERE status = 'FAIL' AND defect_id IS NULL;
```

**📤 Output:**

| execution_id | test_case_id | status | defect_id |
| --- | --- | --- | --- |
| 5 | 103 | FAIL | NULL |


### ✅ Check 4 — Aggregation validation (UI ke number se match)
*UI dashboard dikha raha hai "Pass rate: 62.5%". DB se verify karo:*
```sql
SELECT COUNT(*) AS total_runs,
       SUM(CASE WHEN status = 'PASS' THEN 1 ELSE 0 END) AS passed,
       ROUND(100.0 * SUM(CASE WHEN status = 'PASS' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pass_rate_pct
FROM test_executions;
```

**📤 Output:**

| total_runs | passed | pass_rate_pct |
| --- | --- | --- |
| 8 | 5 | 62.5 |


### 🧰 Sab ek saath — **Data Quality Report** (UNION ALL se)
```sql
SELECT 'FAIL run without defect' AS check_name, COUNT(*) AS violations
FROM test_executions
WHERE status = 'FAIL' AND defect_id IS NULL

UNION ALL

SELECT 'Orphan executions', COUNT(*)
FROM test_executions te
WHERE NOT EXISTS (SELECT 1 FROM test_cases tc WHERE tc.test_case_id = te.test_case_id)

UNION ALL

SELECT 'Test cases never executed', COUNT(*)
FROM test_cases tc
WHERE NOT EXISTS (SELECT 1 FROM test_executions te WHERE te.test_case_id = tc.test_case_id)

UNION ALL

SELECT 'Duplicate emails', COUNT(*)
FROM (SELECT email FROM users GROUP BY email HAVING COUNT(*) > 1) d;
```

**📤 Output:**

| check_name | violations |
| --- | --- |
| FAIL run without defect | 1 |
| Orphan executions | 1 |
| Test cases never executed | 2 |
| Duplicate emails | 2 |


> 🏭 Ye ek hi query CI pipeline mein chala ke `violations > 0` pe build fail kar sakte ho.

### 🔄 Reconciliation template (migration / ETL ke baad)
```sql
-- 1) Row count match?
SELECT (SELECT COUNT(*) FROM source_table) AS src_cnt,
       (SELECT COUNT(*) FROM target_table) AS tgt_cnt;

-- 2) Source mein hai, target mein NAHI (missing)
SELECT id, col1 FROM source_table
EXCEPT
SELECT id, col1 FROM target_table;

-- 3) Target mein hai, source mein NAHI (extra)
SELECT id, col1 FROM target_table
EXCEPT
SELECT id, col1 FROM source_table;

-- 4) Numeric column ka checksum
SELECT SUM(amount), COUNT(DISTINCT customer_id) FROM source_table;
SELECT SUM(amount), COUNT(DISTINCT customer_id) FROM target_table;
```
*(MySQL 8.0.31 se pehle `EXCEPT` nahi tha → `LEFT JOIN ... IS NULL` / `NOT EXISTS` use karo.)*

## 🐍 Python + pytest mein DB Validation

```python
# conftest.py
import pymysql
import pytest


@pytest.fixture(scope="session")
def db_connection():
    conn = pymysql.connect(
        host="localhost", user="qa_user", password="***", database="qa_db",
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=False,            # transaction khud control karenge
    )
    yield conn
    conn.close()


@pytest.fixture
def db(db_connection):
    cur = db_connection.cursor()
    yield cur
    db_connection.rollback()         # har test ke baad rollback → DB saaf
    cur.close()
```

```python
# test_db_validation.py
def test_every_failed_run_has_defect(db):
    db.execute(
        "SELECT COUNT(*) AS cnt FROM test_executions "
        "WHERE status = %s AND defect_id IS NULL",
        ("FAIL",),                    # ✅ parameterized → SQL injection nahi
    )
    assert db.fetchone()["cnt"] == 0, "FAIL runs must have defect_id"


def test_order_saved_after_api_call(api_client, db):
    resp = api_client.post("/orders", json={"customer_id": 201, "amount": 500})
    order_id = resp.json()["order_id"]

    db.execute("SELECT customer_id, amount FROM orders WHERE order_id = %s", (order_id,))
    row = db.fetchone()

    assert row is not None, "API ne success diya par DB mein row nahi"
    assert row["customer_id"] == 201
    assert row["amount"] == 500
```

| Best practice | Kyun |
| --- | --- |
| ✅ **Parameterized queries** (`%s` / `?`), kabhi f-string nahi | **SQL Injection** se bachav |
| ✅ Fixture mein **rollback** | Test data DB mein na bache |
| ✅ Async system mein **poll with timeout** (retry) | Eventual consistency — row turant na aaye |
| ✅ Sirf **apne test data** ko assert/cleanup karo | Shared DB mein doosron se clash nahi |
| ✅ `SELECT *` ki jagah **columns likho** | Schema badle to test na tute / na chupke fail ho |
| ✅ DB credentials **env vars / secrets** mein | Code mein password kabhi nahi |

> Python tumhari strength hai, isliye yahan sirf **pattern** diya hai — baaki framework (Playwright/pytest) ke saath jod lo.

## 🧪 Database Testing ke types (Interview)

| Type | Kya check hota hai |
| --- | --- |
| **Structural** | Schema, tables, columns, constraints, indexes, keys |
| **Functional** | Stored procedures, triggers, functions, CRUD ka sahi kaam |
| **Data integrity** | Duplicates, orphans, NULLs, constraint violations |
| **Non-functional** | Performance (slow queries, indexes), load, security (access, SQL injection) |

## ⚠️ Common Mistakes
```diff
- cursor.execute(f"SELECT * FROM users WHERE email = '{email}'")   -- SQL Injection
+ cursor.execute("SELECT * FROM users WHERE email = %s", (email,))

- Test ke baad cleanup nahi                                         -- agle run mein duplicate / flaky
+ rollback fixture ya uniquely-tagged data ka delete

- API response dekh ke "pass" maan liya                             -- DB mein save hua?
+ DB assertion bhi lagao
```

## 🎯 Practice
**Q.** "**Kitne test cases ke kam-se-kam ek FAIL run mein defect log nahi hua?**" — ek query likho.
<details><summary>✅ Solution</summary>

```sql
SELECT COUNT(DISTINCT test_case_id) AS test_cases_with_unlogged_failures
FROM test_executions
WHERE status = 'FAIL' AND defect_id IS NULL;
```

**📤 Output:**

| test_cases_with_unlogged_failures |
| --- |
| 1 |

</details>

## 📌 Quick Review
- UI/API ke baad **DB assertion** = asli verification
- DQ checks: duplicates · orphans · NULL/business rules · aggregates
- pytest: **parameterized query + rollback fixture**

---
