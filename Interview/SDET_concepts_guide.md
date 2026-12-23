# SDET Concepts: ek baar padho, samjho, aur interview me bolo

*23 Dec 2026. Focus: testing theory + Playwright + pytest + API + CI/CD. Selenium coding nahi hai, sirf uski zaroori theory.*

## Is file ko kaise use karein

Poori file ek baithak me mat padho. Neeche 2 hafte ka plan hai, roz 2-3 concept.

Har concept me ye cheezein milengi:

1. **Samjho:** aasan bhasha me matlab, example ke saath
2. **Kaise poocha jata hai:** interviewer ke shabdon me
3. **Bolne wala jawab:** lagbhag 30 second ka. Ye simple English me hai kyunki interview me aksar English me bolna padta hai. Ise ratna nahi hai, apne shabdon me bolna hai.
4. **Follow-up aur galti:** agla sawal kya aa sakta hai, aur log kahan phisalte hain

**Poori file me ek hi example chalega: "KhanaApp"**, ek food delivery app jisme login, search, cart, coupon, payment aur order tracking hai. Ek hi app baar-baar dekhne se concepts jaldi judte hain.

### Frequency ka nishaan kaise laga hai

Koi official data nahi hota ki kaunsa sawal kitni baar poocha gaya. Isliye maine **7 interview question lists** aur **8 real interview experiences** padhe aur gina ki har topic kitni jagah aaya. Ginti sabse neeche table me hai.

| Nishaan | Matlab |
|---|---|
| 🔥🔥🔥 | 7 me se 5+ lists me, ya 4 lists + kam se kam 1 real interview me |
| 🔥🔥 | 3-4 lists me |
| 🔥 | 1-2 lists me, ya mera andaza ki ye kaam aayega |

Ye chhota sample hai, isliye ise ishara samjhein, guarantee nahi. Playwright ke topics (Concept 18, 19 aur 21) alag se 2 Playwright lists se dekhe hain: dono me aaya to 🔥🔥.

### Time kam ho to sirf ye 12 padho

Concept 3 (functional/non-functional), 4 (levels), 5 (smoke/sanity/regression), 7 (test design), 8 (test case), 9 (severity/priority), 10 (bug life cycle), 16 (kya automate karein), 20 (flaky tests), 22 (API testing), 24 (CI/CD), aur Part F (login page kaise test karoge).

---

# Part A: Testing ki neev

## 1. Testing kya hai, aur SDET kya karta hai? 🔥🔥

**Samjho**

Testing ka matlab sirf "app chala ke dekhna" nahi hai. Testing ka matlab hai **ye pata lagana ki product me kya risk hai, users se pehle**.

Socho KhanaApp me payment ho gayi, paise kat gaye, par order nahi bana. Agar ye user ko mila to paisa wapas, gussa, aur bharosa khatam. Agar tester ko mila to bas ek ticket.

Teen roles me fark:

| Role | Kya karta hai | KhanaApp me |
|---|---|---|
| Manual QA | Khud app chala ke test karta hai | Coupon laga ke dekhta hai |
| Automation tester | Test scripts likhta hai | Coupon test ka Playwright script |
| **SDET** | Developer ki tarah code likhta hai, par testing ke liye: framework, tools, CI, API tests | Poora framework banata hai jo har code change pe khud chale |

**QA vs QC vs Testing:**
- **QA (Quality Assurance):** process theek karo taaki bug bane hi na. Jaise code review ka rule.
- **QC (Quality Control):** bane hue product me kami dhoondo.
- **Testing:** QC ka ek hissa, yaani product ko chala kar ya review karke check karna.

**Kaise poocha jata hai:** "What does an SDET do?" / "How is an SDET different from a manual tester?"

**Bolne wala jawab**
> "An SDET is an engineer who writes code to test software. A manual tester mainly executes tests by hand. An SDET also builds the automation framework, writes UI and API tests, and connects them to CI/CD so that every code change is checked automatically. I come from Python development, so I look at testing from both sides: how a feature is built and how it can break."

**Follow-up: "Developer se SDET kyun banna chahte ho?"**
Sach bolo aur positive raho. Jaise: "API banate waqt mujhe edge cases sochna aur unhe automate karna zyada pasand aaya."

**Galti:** "Development mushkil lagi isliye testing" kabhi mat bolna.

---

## 2. Verification vs Validation 🔥🔥

**Samjho**

- **Verification:** *Kya hum cheez sahi tareeke se bana rahe hain?* Requirement/design se milaan. Aksar bina code chalaye: review, walkthrough.
- **Validation:** *Kya humne sahi cheez banayi?* User ki asli zaroorat poori hui ya nahi. Aksar app chala ke.

Ghar ka example: naksha check karna ki 3 kamre likhe hain, ye **verification** hai. Ghar me reh kar pata chalna ki kitchen bahut chhota hai, ye **validation** hai.

KhanaApp: requirement me likha tha "order cancel karne ke liye 5 steps". App me bilkul 5 steps bane. Verification pass. Par user pareshan hai ki cancel karna itna lamba kyun hai. Validation fail.

Isi se juda hai **static vs dynamic testing**:
- **Static:** code chalaye bina check. Requirement review, code review, linting.
- **Dynamic:** code chala ke check. Baaki lagbhag saari testing.

**Kaise poocha jata hai:** "Difference between verification and validation?"

**Bolne wala jawab**
> "Verification checks whether we are building the product right, for example by reviewing requirements, design and code. Validation checks whether we built the right product, usually by running it against real user needs. A feature can match the document perfectly and still fail validation because the user finds it hard to use."

**Yaad rakhne ka trick:** Veri**fi**cation = **fi**les dekho. Vali**da**tion = **da**baa ke chalao.

---

## 3. Testing ke types: Functional aur Non-functional 🔥🔥

Ye wahi topic hai jiske baare me aapne poocha tha.

**Samjho**

- **Functional testing:** app **kya** karti hai? Feature sahi kaam kar raha hai ya nahi.
- **Non-functional testing:** app **kaisi** chalti hai? Tez hai, safe hai, aasan hai ya nahi.

Car ka example: brake dabane pe gaadi rukti hai, ye functional hai. 100 ki speed pe kitne meter me rukti hai, kitni aaram se rukti hai, ye non-functional hai.

KhanaApp ka "Place Order" button:

| Functional sawal | Non-functional sawal |
|---|---|
| Button dabane pe order banta hai? | 10,000 log ek saath dabayein to chalega? (load) |
| Khaali cart pe rokta hai? | 2 second me response aata hai? (performance) |
| Sahi amount katta hai? | Koi doosre ka order dekh sakta hai? (security) |
| Coupon sahi lagta hai? | Naya user bina madad ke order kar lega? (usability) |

### Functional testing ke types

| Type | Matlab | KhanaApp example |
|---|---|---|
| Unit | Ek chhota function akela | `calculate_discount()` sahi number deta hai |
| Integration | Do hisse saath me | Cart service aur Coupon service |
| System | Poori app | Login se order tak |
| Acceptance (UAT) | Business/user haan bolta hai | Restaurant owner check karta hai |
| Smoke | Build zinda hai? | App khulti hai, login hota hai |
| Sanity | Naya change theek hai? | Coupon bug fix hua, bas coupon dekho |
| Regression | Purana toota to nahi? | Coupon fix ke baad payment ab bhi chalti hai? |
| API testing | UI ke bina backend | `POST /orders` sahi response deta hai |

### Non-functional testing ke types

| Type | Matlab | KhanaApp example |
|---|---|---|
| Performance | Speed aur stability | Search 2 second se kam me |
| Security | Data safe hai? | URL me order id badal kar doosre ka order na dikhe |
| Usability | Istemal aasan hai? | Cancel button aasani se mile |
| Compatibility | Alag browser/device | Chrome, Safari, chhota phone |
| Accessibility | Sabke liye chalta hai | Screen reader button ka naam padhe |
| Reliability | Lambe time tak bina toote | 24 ghante chale, crash na ho |
| Localization | Bhasha/region | Hindi text button se bahar na nikle |

### Performance testing ke 4 type (follow-up me aksar yahi aate hain) 🔥🔥🔥

Ek pul (bridge) socho:

- **Load:** jitni gaadiyan roz aati hain, utni daalo. *Normal expected users pe sab theek?*
- **Stress:** gaadiyan badhate jao jab tak dikkat na aaye. *Limit kahan hai, aur tootne ke baad sambhalta kaise hai?*
- **Spike:** achanak bheed. *India-Pakistan match shuru hua aur sab ne ek saath order kiya.*
- **Soak (endurance):** normal load, par ghanton tak. *Memory leak pakadne ke liye.*

Naapte kya hain: **response time** (kitni der lagi), **throughput** (ek second me kitni requests), **error rate** (kitni fail). Response time average se nahi, **p95** se bolo. p95 = 2 second ka matlab: 95% requests 2 second ya usse kam me poori hui. Average kuch bahut slow users ko chhupa deta hai.

**Kaise poocha jata hai:** "Difference between functional and non-functional testing?" / "What types of testing do you know?" / "Load vs stress testing?"

**Bolne wala jawab**
> "Functional testing checks what the system does, for example whether placing an order creates the right order. Non-functional testing checks how well it does it: speed, security, usability and so on. For a food app, 'the coupon reduces the bill' is functional. 'Checkout responds within two seconds with ten thousand users' is non-functional. We need both, because a correct but very slow checkout still loses customers."

**Follow-up: "Aapne performance testing ki hai?"**
Nahi ki to seedha bolo: "I know the concepts and metrics, but I have not run a full performance test in a project yet." Jhooth pakda jata hai, kyunki agla sawal tool pe hoga.

**Galti:** "Regression non-functional hai" mat bolna. Smoke aur regression batate hain test **kab aur kyun** chalta hai. Aam taur pe functional tests hote hain, par performance regression bhi ho sakti hai.

---

## 4. Test levels aur Test Pyramid 🔥🔥🔥

*(Levels 🔥🔥🔥, Pyramid akela 🔥)*

**Samjho: 4 levels**

Bike banane jaisa socho:

1. **Unit:** sirf brake ka ek part check. Zyada tar developer karta hai.
2. **Integration:** brake aur pahiya jude, ab saath me chalte hain?
3. **System:** poori bike chala ke dekho.
4. **Acceptance (UAT):** customer test ride leke bolta hai "haan, yahi chahiye".

**Integration testing ke tareeke** (Coditas ke interview me poocha gaya):

- **Top-down:** upar ke module se shuru. Neeche wala bana nahi, to uski jagah nakli **stub** lagao.
- **Bottom-up:** neeche se shuru. Upar wala bana nahi, to use call karne ke liye nakli **driver** lagao.
- **Big bang:** sab ek saath jodo. Bug aaya to pata nahi chalta kahan se aaya.

Yaad rakho: **S**tub = neeche (**s**ubordinate, jise call kiya jata hai). Driver = upar (jo gaadi chalata hai, yaani call karta hai).

**Alpha vs Beta** 🔥🔥: Alpha company ke andar hoti hai, release se pehle. Beta asli users ke paas unke apne device pe.

**Test Pyramid**

```
        /\
       /UI\          kam   : slow, mehenge, jaldi tootte hain
      /----\
     / API  \        beech : tez, stable
    /--------\
   /  Unit    \      zyada : sabse tez, sabse saste
  /____________\
```

Kyun? Maan lo coupon ke 20 rules hain.
- 20 UI tests: har ek me login, cart, coupon. Andaazan 20 x 30 sec = 10 minute.
- 20 unit/API tests + 1-2 UI tests: 1-2 minute me ho jaye.

Coverage lagbhag same, speed kai guna. Isliye **har cheez ko us sabse neeche ke level pe test karo jahan wo pakdi ja sake**.

Ulta pyramid (**ice cream cone**): bahut saare UI tests, kam unit tests. Suite slow aur flaky ho jati hai.

**Kaise poocha jata hai:** "What are the levels of testing?" / "What is the right balance between unit, API and UI tests?"

**Bolne wala jawab**
> "There are four common levels: unit, integration, system and acceptance. The test pyramid tells us how many tests to keep at each level: many fast unit tests, fewer API or integration tests, and a small number of UI tests for critical user journeys. For example, I would test twenty coupon rules at API level and keep only one or two UI tests to confirm the user can apply a coupon."

**Follow-up: "System aur integration testing me fark?"**
Integration do hisson ke **beech ka connection** dekhti hai. System testing **poori app** ko requirement ke hisaab se.

---

## 5. Smoke vs Sanity vs Regression vs Retesting 🔥🔥🔥

Ye Coditas ke Associate SDET interview me seedha poocha gaya tha.

**Samjho ek kahani se**

KhanaApp ki nayi build aayi. Bug tha: "SAVE50 coupon lagane pe discount do baar lag raha hai". Developer ne fix kiya.

1. **Smoke:** App khuli? Login hua? Search chala? Order screen khuli? 5-10 minute. *Fail hua to build wapas, aage test karna bekaar.*
2. **Retesting:** Wahi SAVE50 wala bug, wahi steps. Discount ab ek hi baar? *Bug sach me gaya?*
3. **Sanity:** Coupon area ke aas-paas thoda aur dekho: doosra coupon, coupon hatana. *Ye hissa samajhdaari se kaam kar raha hai?*
4. **Regression:** Payment, order history, refund, cart sab dobara. *Fix ne kahin aur kuch toda to nahi?*

| | Smoke | Sanity | Regression | Retesting |
|---|---|---|---|---|
| Sawal | Build test karne layak hai? | Ye change theek dikhta hai? | Purana kuch toota? | Ye bug gaya? |
| Kitna chauda | Poori app, upar-upar | Ek hissa, thoda gehra | Poori app, gehra | Sirf ek bug |
| Kab | Har nayi build | Chhote change ke baad | Release se pehle / har merge | Bug fix ke baad |
| Automate? | Haan, zaroor | Aksar manual | Haan, sabse zyada fayda | Pehle manual, phir regression me jodo |

**Yaad rakhne ka trick:** Smoke = doctor nabz dekhta hai. Sanity = jis haath me dard tha wo dekha. Regression = full body checkup.

**Kaise poocha jata hai:** "Difference between smoke and sanity?" / "Retesting vs regression?"

**Bolne wala jawab**
> "Smoke testing is a quick check of the main features to decide whether a new build is stable enough to test. Sanity testing is a narrow check of one area after a small change. Regression testing confirms that existing features still work after a change. Retesting means running the same failed test again to confirm that the bug is fixed. In CI, I would run smoke tests on every pull request and the full regression suite nightly or before a release."

**Follow-up: "Regression suite me kya rakhoge?"** 🔥
1. Jisse paisa/business juda hai: login, payment, order
2. Jo hissa baar-baar badalta hai
3. Jahan pehle bugs nikle hain
4. Har fixed bug ka ek test, taaki wo wapas na aaye

**Follow-up: "Regression bahut lamba ho gaya, kya karoge?"**
Parallel chalao, UI tests ko API level pe le jao, duplicate tests hatao, aur PR pe sirf smoke + change se jude tests chalao.

**Galti:** Smoke aur sanity ki definition company ke hisaab se thodi badalti hai (ISTQB ke syllabus me main zor confirmation aur regression pe hai). Interviewer alag bole to behes mat karo, bolo "In my understanding... but I know some teams use it differently."

---

## 6. SDLC, STLC, Test Plan aur Agile 🔥🔥🔥

**Samjho**

- **SDLC:** software banane ka poora safar: Requirement → Design → Coding → Testing → Deployment → Maintenance
- **STLC:** us safar me testing ka apna safar

**STLC ke 6 steps, KhanaApp ke "Schedule Order" feature pe:**

| Step | Kya karte hain | Example | Kya milta hai |
|---|---|---|---|
| 1. Requirement analysis | Padho aur sawal poocho | "Kitne din aage tak schedule ho sakta hai?" | Sawalon ki list, RTM |
| 2. Test planning | Kaun, kya, kab, kaise | 3 din, API + UI | Test plan |
| 3. Test case design | Cases aur data likho | Kal ka order, past time ka order | Test cases |
| 4. Environment setup | Server, data, access | QA server pe test restaurant | Taiyaar environment |
| 5. Execution | Chalao, bug daalo | 40 cases, 3 bugs | Result + bugs |
| 6. Closure | Report aur seekh | "Timezone pe pehle dhyan dena tha" | Summary report |

**Entry aur exit criteria** 🔥🔥
- **Entry:** testing shuru karne ki shart. *Build deploy hui, smoke pass, test data ready.*
- **Exit:** testing rokne ki shart. *Saare critical cases chale, koi critical bug khula nahi, report bani.*

**Test Plan vs Test Strategy** 🔥🔥🔥
- **Strategy:** company/product level ka tareeka. Kam badalta hai. *"Hum API pehle automate karenge, Playwright use karenge."*
- **Plan:** ek release/feature ka plan. *"Schedule Order ko 10-12 tareekh me RK test karega, scope ye hai, risk ye hai."*

**RTM (Requirement Traceability Matrix)** 🔥🔥: ek table jo har requirement ko uske test cases se jodti hai. Isse turant dikhta hai ki kaunsi requirement bina test ke reh gayi.

| Requirement | Test cases | Status |
|---|---|---|
| R1: 7 din tak schedule | TC1, TC2, TC3 | Pass |
| R2: Schedule cancel | (khaali) | **Gap** |

**Agile me kaise hota hai**

Kaam 1-4 hafte ke **sprint** me hota hai. Testing aakhir me nahi, story ke saath-saath hoti hai.
- **Sprint planning:** kya banega. Tester poochta hai "ise test kaise karenge?"
- **Daily standup:** kal kya kiya, aaj kya, kahan atke
- **Sprint review:** demo
- **Retrospective:** kya behtar karein

**Shift-left** 🔥🔥: testing ko pehle le aao. Requirement padhte waqt hi pooch liya "past time pe kya hoga?", to bug code hone se pehle hi khatam. Jitna der se bug mile, utna mehenga.
**Shift-right:** release ke baad bhi dekho: monitoring, thode users pe pehle release (canary).

**Kaise poocha jata hai:** "Explain STLC." / "Test plan vs test strategy?" / "What is shift-left?"

**Bolne wala jawab**
> "STLC has six phases: requirement analysis, test planning, test case design, environment setup, execution and closure. In Agile these are not long separate phases. They happen inside each sprint for every story. I like to start at the requirement stage by asking questions and listing edge cases, because a bug found there costs much less than one found in production. That is the idea of shift-left."

**Follow-up: "Kab pata chalega ki testing kaafi ho gayi?"** 🔥
"100% testing possible nahi hai. Main exit criteria dekhunga: critical flows covered, koi critical bug open nahi, bache hue risk team ko pata hain aur unhone accept kiye."

---

# Part B: Test cases aur bugs

## 7. Test design: kam cases me zyada bugs 🔥🔥🔥

**Samjho: problem kya hai?**

KhanaApp me ek item ki quantity 1 se 10 tak ho sakti hai. User kuch bhi daal sakta hai: -5, 0, 1, 5, 10, 11, 999, "abc". Sab test nahi kar sakte. To **samajhdaari se chuno**.

### a) Equivalence Partitioning (EP)

Values ko groups me baanto. Ek group ki saari values ke saath app ek jaisa bartaav karti hai, to **har group se ek value kaafi hai**.

| Group | Values | Ek chuno | Result |
|---|---|---|---|
| Kam | 0, -1, -100 | -5 | Reject |
| Sahi | 1 se 10 | 5 | Accept |
| Zyada | 11, 50, 999 | 50 | Reject |

### b) Boundary Value Analysis (BVA)

Bugs aksar **kinaare** pe hote hain. Kyun? Kyunki developer galti se `<= 10` ki jagah `< 10` likh deta hai. 5 pe pata nahi chalega, 10 pe turant pakda jayega.

Range 1-10 ke liye: **0, 1, 10, 11** (2-value BVA). Aur gehra chahiye to **0, 1, 2, 9, 10, 11** (3-value BVA).

pytest me aisa dikhta hai:

```python
import pytest

def is_valid_quantity(q):
    return 1 <= q <= 10

@pytest.mark.parametrize("q, expected", [
    (0, False),    # boundary ke neeche
    (1, True),     # lower boundary
    (5, True),     # EP: valid group
    (10, True),    # upper boundary
    (11, False),   # boundary ke upar
])
def test_quantity(q, expected):
    assert is_valid_quantity(q) == expected
```

**Khud karke dekho:** `<= 10` ko `< 10` kar do. Sirf `10` wala test fail hoga. Yahi BVA ki taakat hai.

### c) Decision Table

Jab **kai conditions milkar** result banati hain. Rule: naya user **aur** order 199 ya zyada, tabhi coupon lagega.

| | Case 1 | Case 2 | Case 3 | Case 4 |
|---|---|---|---|---|
| Naya user? | Haan | Haan | Nahi | Nahi |
| Order ≥ 199? | Haan | Nahi | Haan | Nahi |
| **Coupon lage?** | **Haan** | Nahi | Nahi | Nahi |

2 conditions = 4 cases, 3 conditions = 8. Table banane se koi combination chhoot-ta nahi.

### d) State Transition

Jab cheez ki **haalat (state)** badalti hai aur har haalat me alag kaam allowed hai.

```
Placed → Preparing → Out for delivery → Delivered
   \________/
   yahan tak cancel allowed
```

- Sahi raasta: Placed → Cancel ✔
- Galat raasta (yahan bugs milte hain): Delivered → Cancel ✘ rukna chahiye

### e) Error guessing aur Exploratory testing 🔥🔥🔥

- **Error guessing:** anubhav se andaza. Double click, back button, net band, emoji, bahut lamba naam.
- **Exploratory:** likhe hue cases ke bina, par **ek maqsad aur time limit** ke saath. "Agle 45 minute me coupon ko todne ki koshish." Seekhte jao, test karte jao, note karte jao.
- **Ad-hoc / monkey:** bina plan ke idhar-udhar. Exploratory isse alag hai kyunki usme goal aur notes hote hain.

**Kaise poocha jata hai:** "Age field 18 se 60 accept karta hai. BVA se test cases batao." (Ye ek January 2026 ke QA interview me aaya tha.)

**Jawab:** 17 (reject), 18 (accept), 60 (accept), 61 (reject). Phir ek kadam aage: "Plus one middle value like 35, and invalid inputs like blank, text, decimal and negative numbers."

**Bolne wala jawab**
> "I use equivalence partitioning to divide inputs into groups that should behave the same, and I pick one value from each group. Then I use boundary value analysis at the edges, because off-by-one mistakes are common there. For an age field from 18 to 60, I test 17, 18, 60 and 61, one middle value like 35, and invalid inputs like blank or text. When several conditions combine, I use a decision table."

**Galti:** Sirf valid values batana. Interviewer negative cases ka intezaar karta hai.

---

## 8. Test scenario, test case, positive/negative testing 🔥🔥🔥

**Samjho**

- **Test scenario:** *kya* test karna hai, ek line me. "User coupon laga sake, ye check karo."
- **Test case:** *kaise* test karna hai, poore steps ke saath.
- **Test suite:** cases ka group. "Coupon suite", "Smoke suite".

Ek scenario se kai test cases nikalte hain:

**Scenario:** Coupon apply karna
- TC1: valid coupon (positive)
- TC2: expired coupon (negative)
- TC3: order 198 rupaye, limit 199 (boundary)
- TC4: wahi coupon do baar (negative)

**Achha test case kaisa dikhta hai:**

| Field | Value |
|---|---|
| ID | TC_COUPON_02 |
| Title | Expired coupon pe error dikhe aur total na badle |
| Precondition | User logged in, cart total ₹500, coupon OLD50 kal expire hua |
| Steps | 1. Cart kholo 2. OLD50 daalo 3. Apply dabao |
| Test data | OLD50 |
| **Expected** | "Coupon expired" message dikhe **aur** total ₹500 hi rahe |
| Actual | (chalane ke baad bharo) |
| Status | Pass / Fail |

Expected result me do baatein hain: message **aur** total. Sirf message check karte to wo bug chhoot jata jisme message aata hai par discount bhi lag jata hai.

- **Positive testing:** sahi input pe sahi kaam
- **Negative testing:** galat input pe app sambhal ke mana kare, crash na ho

**Kaise poocha jata hai:** "Test scenario vs test case?" / "What makes a good test case?"

**Bolne wala jawab**
> "A test scenario says what to test, for example 'verify coupon on checkout'. A test case says how to test it, with preconditions, steps, data and the expected result. One scenario usually gives several test cases: valid coupon, expired coupon, order below the minimum amount. A good test case is independent, repeatable, and has a clear expected result that anyone can check."

**Galti:** Expected result me "should work properly" likhna. Saaf likho *kya* dikhna chahiye.

---

## 9. Severity vs Priority 🔥🔥🔥

Meri ginti me sabse upar walon me se ek: 7 me se 6 lists me, aur ek January 2026 ke real interview me bhi.

**Samjho**

- **Severity:** bug se **kitna nuksaan** hai? Technical sawal. Aksar tester tay karta hai.
- **Priority:** bug **kitni jaldi** theek karna hai? Business sawal. Aksar product owner/manager tay karta hai.

Hospital ka example: kisi ki haddi tooti hai (gambhir) to severity high. Doctor pehle kise dekhega, wo priority hai.

**Chaaron combination (ye examples yaad rakho, zaroor pooche jaate hain):**

| | **High Priority** | **Low Priority** |
|---|---|---|
| **High Severity** | Payment pe paise kat-te hain, order nahi banta | 5 saal purane, bahut kam use hone wale browser me app crash |
| **Low Severity** | Home page pe company ka naam galat: "KhanaAap" | Privacy page ke footer me chhoti spelling galti |

"Low severity, high priority" sabse zyada phasata hai. Socho: logo galat hone se **kaam to chal raha hai** (low severity), par **lakhon log dekh rahe hain** (high priority).

**Kaise poocha jata hai:** "Difference between severity and priority? Give an example of high severity and low priority."

**Bolne wala jawab**
> "Severity is how badly the bug affects the system. Priority is how soon it should be fixed. They are not always the same. A wrong company name on the home page is low severity because everything works, but high priority because every customer sees it. A crash in a very old browser that almost nobody uses is high severity but low priority."

**Follow-up: "Developer bole ki ye bug low priority hai, aap nahi maante?"**
"Main behes nahi, data dunga: kitne users pe asar, paise ka nuksaan, screenshot. Phir final faisla product owner ka."

---

## 10. Bug life cycle aur achhi bug report 🔥🔥🔥

**Samjho: bug ka safar**

```
New → Assigned → Open/In Progress → Fixed → Retest → Verified → Closed
                      |                        |
                      |                        └── abhi bhi hai → Reopened → (wapas developer)
                      ├── Rejected      (bug nahi hai, aisa hi banna tha)
                      ├── Duplicate     (pehle se likha hai)
                      ├── Deferred      (baad me karenge)
                      └── Not reproducible (developer ke paas nahi aa raha)
```

Status ke naam har company/Jira me thode alag hote hain. Raasta yahi rehta hai.

**Error, Defect, Failure me fark** 🔥
1. **Error (mistake):** insaan ki galti. Developer ne `<` likha, `<=` chahiye tha.
2. **Defect / Bug:** us galti se code me baithi kami.
3. **Failure:** chalane pe jo galat dikha. User ko 10 quantity pe error aaya.

Error → Defect → Failure. Har defect failure nahi banta, agar wo code kabhi chala hi nahi.

**Achhi bug report** 🔥🔥 (Coditas me poocha gaya: "How would you report a bug?")

> **Title:** Checkout: SAVE50 do baar lagta hai agar Apply jaldi-jaldi 2 baar dabayein
> **Environment:** QA, build 2.4.1, Chrome, Windows 11
> **Steps:** 1. Login 2. ₹500 ka item cart me 3. SAVE50 daalo 4. Apply ko jaldi se 2 baar dabao
> **Expected:** Discount ₹50, total ₹450
> **Actual:** Discount ₹100, total ₹400
> **Kitni baar:** 5 me se 5 baar
> **Severity:** High (paise ka nuksaan)
> **Saboot:** video, aur `POST /apply-coupon` ki 2 requests ka log

Title ka formula: **Kahan + Kya hua + Kab**. "Coupon not working" bekaar title hai.

**Kaise poocha jata hai:** "Explain the bug life cycle." / "What do you write in a bug report?"

**Bolne wala jawab**
> "When I find a bug, I log it as New. The lead assigns it to a developer, who fixes it. I retest it. If it works, I close it. If not, I reopen it. A bug can also be rejected, marked as duplicate, or deferred. My bug report has a clear title, environment, exact steps, expected and actual result, severity and proof such as a screenshot, trace or API log, so the developer can reproduce it without calling me."

**Follow-up: "Developer bole: mere system pe to chal raha hai"** 🔥 (real interview me aaya)
1. Pehle khud dobara check karo, saaf browser me
2. Farak dhoondo: build version, browser, test data, user role, environment
3. Saboot do: video, Playwright trace, network log
4. Saath baith ke 5 minute me dikhao
5. Phir bhi na mile to ticket me saari jaankari likho aur nazar rakho. Chupchaap band mat karo.

---

## 11. Black box, White box, Grey box 🔥🔥

**Samjho**

- **Black box:** code nahi dikhta. Input do, output dekho. *ATM use karna.* EP, BVA, decision table isi ke tareeke hain.
- **White box:** code dikhta hai. Har `if/else` ka raasta check karo. *ATM khol ke uski machine dekhna.*
- **Grey box:** thoda pata hai. API contract ya DB table dikhta hai, poora code nahi. **SDET aksar yahin hota hai.**

**Coverage samjho ek code se:**

```python
def delivery_fee(total):
    fee = 40
    if total >= 500:
        fee = 0
    return fee

assert delivery_fee(500) == 0
assert delivery_fee(499) == 40
```

- Sirf `total=500` ka test: har line chal gayi, **statement coverage 100%**.
- Par `if` ka "False" raasta (499) kabhi check nahi hua, **branch coverage 50%**.

Isliye branch coverage zyada mazboot hai. Aur 100% coverage ka matlab "zero bugs" nahi: coverage batata hai ki line **chali**, ye nahi ki result **sahi** tha.

**Bolne wala jawab**
> "In black box testing I don't look at the code, I only check input and output. In white box testing I use the code to cover its paths and branches. As an SDET I mostly do grey box testing: I know the API contract and the database tables, so I can place an order through the UI and then verify it through the API or the database."

---

## 12. Testing ke 7 principles 🔥

**Samjho** (ISTQB syllabus se, aasan shabdon me)

1. **Testing bug dikhati hai, "bug nahi hai" sabit nahi karti.** Sab pass hua, matlab itna hi ki jo dekha usme nahi mila.
2. **Sab kuch test karna namumkin hai.** Isliye risk dekh ke chuno.
3. **Jaldi test karo, paisa aur time bachao.** (shift-left)
4. **Bugs jhund me rehte hain.** Aksar thode se modules me zyada bugs hote hain. KhanaApp me payment aur coupon.
5. **Same tests baar-baar chalane se naye bugs milna kam ho jaate hain.** Tests update karte raho.
6. **Testing context pe depend karti hai.** Bank app aur game ek jaise test nahi honge.
7. **"Zero bugs" ka matlab "achha product" nahi.** User ko chahiye hi kuch aur tha, to bekaar.

**Kaise poocha jata hai:** "Can we test software 100%?"

**Bolne wala jawab**
> "No. Even a simple form has too many input combinations. So I use risk: I test the features that would hurt users or business the most, I use techniques like boundary values to pick good inputs, and I clearly tell the team what was not tested."

---

## 13. Cross-browser aur compatibility testing 🔥

**Samjho**

Ek hi website alag browser me alag dikh ya chal sakti hai, kyunki har browser ka **engine** alag hai:

| Engine | Browser |
|---|---|
| Chromium (Blink) | Chrome, Edge, Opera |
| Gecko | Firefox |
| WebKit | Safari |

KhanaApp: "Schedule Order" ka date picker Chrome me theek, Safari me khulta hi nahi. Chrome aur Edge ka engine same hai, isliye dono me poora test dobara chalane ka fayda kam hai. Chrome ke baad **Safari/WebKit** aur Firefox zyada naye bugs denge.

**Sab combination test nahi kar sakte, to kaise chunein?**
1. Analytics dekho: users kaunse browser/device use karte hain
2. Top combinations pe poora regression
3. Baaki pe sirf smoke
4. Chhoti, medium, badi screen ek-ek

Playwright me: `pytest --browser chromium --browser firefox --browser webkit`. Mobile ke liye device emulation hai (`--device "iPhone 13"`). Dhyan rahe: emulation asli phone nahi hai. Playwright ka WebKit bhi Safari ka engine hai, hu-ba-hu Safari app nahi.

**Bolne wala jawab**
> "I choose browsers based on real user data, not everything. I run the full regression on the most used browser and a smaller smoke suite on the others. Playwright helps because one test can run on Chromium, Firefox and WebKit. For critical mobile flows I would still check on a real device, because emulation does not catch everything."

---

## 14. Stub, Mock aur nakli services 🔥🔥

**Samjho**

KhanaApp payment ke liye bahar ki company (payment gateway) use karti hai. Har test me asli payment? Slow, mehenga, aur unka server band hua to hamara test fail. Isliye **nakli payment** lagate hain.

- **Stub:** bas tay kiya hua jawab deta hai. "Payment? Haan, success."
- **Mock:** jawab bhi deta hai **aur yaad rakhta hai ki use kaise bulaya gaya**. "Mujhe ek hi baar, ₹450 ke saath bulaya gaya tha na?"

```python
from unittest.mock import Mock

def place_order(amount, gateway):
    result = gateway.charge(amount)
    return "PLACED" if result == "success" else "FAILED"

def test_payment_success():
    gateway = Mock()
    gateway.charge.return_value = "success"        # stub wala kaam
    assert place_order(450, gateway) == "PLACED"
    gateway.charge.assert_called_once_with(450)    # mock wala kaam

def test_payment_failure():
    gateway = Mock()
    gateway.charge.return_value = "declined"
    assert place_order(450, gateway) == "FAILED"
```

Dusra test dekho: asli gateway se "declined" laana mushkil hai, mock se ek line.

**Khatra:** mock purana ho gaya aur asli API badal gayi, to test pass par production fail. Isliye **thode tests asli sandbox ke saath** bhi rakho.

**Kaise poocha jata hai:** "How do you test a feature that depends on a third-party service?" / "Stub vs mock?"

**Bolne wala jawab**
> "I mock the third-party service in most tests, so they are fast and stable, and I can easily simulate failures like a declined payment or a timeout. A stub returns a fixed answer, while a mock also lets me verify how it was called. I also keep a few tests against the real sandbox, because a mock can become outdated when the real API changes."

---

## 15. Logs se root cause nikalna (RCA) 🔥🔥

**Samjho**

Tester ka kaam "order fail hua" kehna hai. **SDET** ka kaam batana hai "order fail hua **kyunki** payment service ne timeout diya". Yahi aapko alag dikhata hai, aur backend background yahan seedha kaam aata hai.

**Raasta: upar se neeche jao, dekho kahan toota**

```
UI (screen) → Network (API call) → Server logs → Database → Bahar ki service
```

**Example: "Place Order" dabaya, spinner ghoomta raha**

1. **Browser console:** koi JavaScript error? Nahi.
2. **Network tab:** `POST /orders` ka status? `500`. To gadbad backend me hai, UI me nahi.
3. **Request sahi thi?** Body me amount, item sab theek. To frontend ne sahi bheja.
4. **Server log:** us request ka **request id / correlation id** ya exact time lekar dhoondo:
   ```
   10:42:07 INFO  req=ab12 POST /orders user=77
   10:42:07 INFO  req=ab12 calling payment-gateway
   10:42:37 ERROR req=ab12 payment-gateway timeout after 30s
   10:42:37 ERROR req=ab12 500 Internal Server Error
   ```
5. **Nateeja:** payment gateway 30 second tak nahi bola, aur app ne ye case sambhala nahi.
6. **Asli bug:** gateway slow hona nahi. Asli bug ye ki app ne user ko saaf message nahi diya.

**Status code se jaldi andaza:** 4xx = pehle request dekho (data, token, URL). 5xx = pehle server logs dekho. 200 par screen galat = pehle response body, phir frontend dekho.

**5 Whys:** "kyun" poochte jao. Order fail kyun? Timeout. Sambhala kyun nahi? Error handling nahi thi. Test me kyun nahi pakda? Timeout ka test hi nahi tha. **To ab wo test jodo.**

**Kaise poocha jata hai:** "A test failed. How do you find the root cause?" / "Page loads slowly in production but is fine in staging, what will you check?"

**Bolne wala jawab**
> "I go layer by layer. First I reproduce it and check the browser console and network calls. If the API returned an error, I check whether the request was correct. Then I use the request ID or timestamp to find the server logs, and I check the database if needed. This tells me if the problem is in the frontend, backend, data or a third-party service. I add that evidence to the bug report and also add a test so it does not come back."

---

# Part C: Automation aur Playwright

## 16. Kya automate karein, kya nahi 🔥🔥🔥

**Samjho**

Automation ek machine kharidne jaisa hai. Lagane me kharcha, chalane me sasta, par **marammat** bhi lagti hai. Jo kaam roz hota hai uske liye machine lo. Saal me ek baar ke kaam ke liye nahi.

| Automate karo ✔ | Manual rakho ✘ |
|---|---|
| Baar-baar chalta hai (smoke, regression) | Ek baar ka test |
| Stable feature | Roz badal raha UI |
| Bahut saare data ke saath | "Dekhne me achha lagta hai?" |
| Paise wale critical flows | Exploratory testing |
| Insaan se galti hone wala kaam | CAPTCHA, asli OTP |

**OTP/CAPTCHA pe follow-up:** "CAPTCHA ko automate nahi karte. Test environment me use band karwate hain ya test key lagate hain. OTP ke liye test number, fixed OTP ya API/DB se OTP lete hain."

**Kaise poocha jata hai:** "How do you decide what to automate?" / "Can automation replace manual testing?"

**Bolne wala jawab**
> "I automate tests that run often, are stable, and protect important business flows, like login, payment and order placement. I keep exploratory testing, usability checks and one-time tests manual. I also ask at which level to automate: if an API test can catch the bug, I don't write a UI test. Automation does not replace manual testing; it frees testers from repeated checks so they can explore."

**Galti:** "100% automation karunga" bolna. Ye naya hone ki nishaani hai.

---

## 17. Automation framework aur Page Object Model 🔥🔥🔥

*(Framework 🔥🔥🔥, POM akela 🔥🔥)*

POM ka code [SDET_SQL_Playwright_pytest_questions.md](SDET_SQL_Playwright_pytest_questions.md) ke Q35 me aur folder structure Q49 me hai. Yahan **kyun** samjho.

**Samjho: POM kyun?**

50 tests login karte hain, aur har test me login button ka locator likha hai. Kal button ka naam "Login" se "Sign in" ho gaya.

- **POM ke bina:** 50 jagah badlo.
- **POM ke saath:** `LoginPage` me **1 jagah** badlo.

Yahi poora concept hai: **page ka "kaise" ek class me, test me sirf "kya".**

```
Bina POM:  page.get_by_label("Email").fill(...); page.get_by_label("Password").fill(...); ...
POM ke saath:  login_page.login("rk", "secret")
```

**POM ke 3 rule:**
1. Locators aur actions page class me
2. **Assertions aam taur pe test me**, taaki test padh ke pata chale kya check ho raha hai
3. Header/menu jaisi common cheez ki alag component class, har page me copy nahi

**OOP kaise jud-ta hai (pakka follow-up):**
- **Encapsulation:** locators class ke andar chhupe
- **Inheritance:** `LoginPage(BasePage)`, common kaam BasePage me
- **Abstraction:** test ko sirf `login()` pata hai, andar ka nahi

**Framework kya hai?** Tests likhne aur chalane ka poora dhaancha: rules + folders + common code.

| Type | Matlab |
|---|---|
| Data-driven | Same test, alag data (CSV/JSON/`parametrize`) |
| Keyword-driven | "Click", "Type" jaise shabdon se test, non-coder bhi likhe |
| BDD | Given/When/Then me simple English |
| Hybrid | Inka mel. *POM + pytest + data-driven = hybrid* |

**BDD ek line me:** `Given` cart me item hai, `When` SAVE50 lagaya, `Then` discount ₹50. Business wale bhi padh sakte hain. **TDD** alag hai: pehle fail hone wala test, phir code, phir saaf-safai.

**Kaise poocha jata hai:** "Explain your automation framework." / "Why Page Object Model?" / "How would you design a framework from scratch?"

**Bolne wala jawab**
> "My framework uses Python, pytest and Playwright. Page classes keep locators and actions. Tests contain only the steps and assertions. Fixtures in conftest handle setup such as login and test data. API helpers create data quickly, and config keeps the URL for each environment. Tests run in CI and save a report with traces for failures. The main benefit is maintenance: if a button changes, I update one page class and not fifty tests."

Ye tabhi bolo jab project me sach me ye sab ho. Jo nahi banaya, use pehle bana lo (2 hafte ke plan me hai) ya mat bolo.

**Follow-up: "POM ka nuksaan?"** Chhote project me zyada code lagta hai, aur ek hi class bahut badi ho sakti hai. Tab use components me todo.

---

## 18. Playwright kaise kaam karta hai, aur Selenium ki zaroori theory 🔥🔥

Fark ki table purani file ke Q21 me hai. Yahan andar ki baat.

**Samjho**

**Selenium:** Test → HTTP request → **Driver** (chromedriver) → Browser. Aam taur pe har command alag request. Jaise har baat ke liye nayi chitthi. Ye **WebDriver** naam ke W3C standard pe chalta hai, isliye lagbhag har browser aur bhasha me milta hai.

**Playwright:** Test ↔ **ek khula connection** ↔ Browser. Jaise phone call chal rahi hai. Browser khud bhi bata sakta hai "network request aayi", "dialog khula". Isliye network mocking aur auto-wait aasan hain.

**Selenium ki itni theory kaafi hai:**
- **WebDriver:** code aur browser ke beech ka standard/API
- **Implicit wait:** har element dhoondne pe ek common max wait
- **Explicit wait:** ek khaas condition ka wait, jaise "clickable hone tak"
- **StaleElementReferenceException:** element pakda, page badla, pakda hua purana ho gaya. Playwright me ye kam pareshan karta hai kyunki locator **har action pe element dobara dhoondta hai**.
- **Selenium Grid:** kai machines/browsers pe tests chalana

**Kaise poocha jata hai:** "Why Playwright over Selenium?" / "You don't know Selenium?"

**Bolne wala jawab**
> "I chose Playwright because it has auto-waiting, browser contexts for isolation, network mocking and the trace viewer built in, so I write less code for stability. Selenium is still a strong choice for large existing suites, and it supports more languages and browser setups. My hands-on experience is with Playwright. I understand Selenium's WebDriver and waits, and since the core ideas are the same, I can pick it up if the project needs it."

**Galti:** "Selenium purana aur bekaar hai" mat bolna. Interviewer ki company shayad wahi use karti ho.

---

## 19. Locator, wait aur assertion: teeno ka asli matlab 🔥🔥

Syntax Q24-26 me hai. Yahan soch.

**Samjho: Locator pata (address) hai, cheez nahi**

`page.get_by_role("button", name="Apply")` likhne se button **abhi nahi** dhoonda jata. Ye bas pata hai. `click()` pe Playwright us waqt dhoondta hai. Isliye page dobara render ho jaye to bhi chalta hai.

**Achha locator kaisa?** User jaise pehchanta hai waise.

| Locator | Kaisa hai | Kyun |
|---|---|---|
| `get_by_role("button", name="Apply")` | Achha | User yahi dekhta hai |
| `get_by_test_id("apply-coupon")` | Achha | Test ke liye hi bana, text badle to bhi chale |
| `.btn-primary` | Kamzor | Design badla, class badli |
| `/html/body/div[2]/div[3]/button` | Bahut kharab | Ek `div` judte hi toota |

**Strict mode:** agar locator pe 2 "Apply" button mil gaye to `click()` error deta hai, andaze se click nahi karta. Hal: `.nth(0)` lagana aakhri raasta hai. Pehle locator ko chhota daayra do: `page.get_by_test_id("cart").get_by_role("button", name="Apply")`.

**Auto-wait kya dekhta hai?** `click()` se pehle: element ek hi hai, dikh raha hai (visible), hil nahi raha (stable), doosri cheez uske upar nahi (receives events), aur enabled hai. Ye sab hote hi click. Isliye 0.2 second me ready to 0.2 second hi lagega.

**`sleep(5)` kyun bura?** Page 1 second me aaya to 4 second barbaad. 6 second me aaya to test fail. Dono taraf nuksaan.

**Auto-wait kya nahi karta?** Wo ye nahi jaanta ki **data** aa gaya. "Total ₹500" dikh raha hai par ₹450 hone wala hai, to `expect(total).to_have_text("₹450")` lagao, jo sahi value aane tak dobara dekhta rehta hai.

**Kaise poocha jata hai:** "What is auto-waiting?" / "How do you write stable locators?" / "Why avoid wait_for_timeout?"

**Bolne wala jawab**
> "A Playwright locator is a description of how to find an element, and it is resolved again at every action. Before clicking, Playwright checks that the element is visible, stable, enabled and not covered. I prefer role, label or test-id locators because they survive design changes. For checks I use expect, which retries until the condition is met. I avoid fixed sleeps, because they are either too long or too short."

---

## 20. Flaky tests 🔥🔥🔥

**Samjho**

**Flaky test:** code nahi badla, phir bhi kabhi pass kabhi fail.

Ye khatarnak kyun? Socho ghar ka alarm roz bina wajah bajta hai. Ek din chor aaya, alarm baja, aur aapne socha "phir se jhootha". **Team tests pe bharosa karna chhod deti hai**, yahi asli nuksaan hai.

**5 bade kaaran aur ilaaj:**

| Kaaran | Example | Ilaaj |
|---|---|---|
| Timing | Result aane se pehle check | `expect` use karo, sleep hatao |
| Shared data | Do tests ek hi user ka cart badal rahe | Har test apna user/data banaye |
| Order pe nirbhar | Test B tabhi chalta hai jab A pehle chale | Har test khud setup kare |
| Bahar ki service | Payment sandbox slow | Mock karo |
| Environment | CI machine slow, timezone alag | Same setup, time fix karo |

**Code me dekho:**

```python
from playwright.sync_api import Page, expect

# FLAKY: text_content() ek baar padhta hai. Total 1 second baad badla to fail.
def test_coupon_flaky(page: Page):
    page.goto("/cart")
    page.get_by_label("Coupon").fill("SAVE50")
    page.get_by_role("button", name="Apply").click()
    assert page.get_by_test_id("total").text_content() == "₹450"

# STABLE: expect sahi value aane tak dobara dekhta hai (default 5 second)
def test_coupon_stable(page: Page):
    page.goto("/cart")
    page.get_by_label("Coupon").fill("SAVE50")
    page.get_by_role("button", name="Apply").click()
    expect(page.get_by_test_id("total")).to_have_text("₹450")
```

**Flaky test mile to 5 kadam:**
1. **Pakka karo:** wahi test 20 baar chalao, dekho kitni baar fail
2. **Saboot dekho:** trace, screenshot, network
3. **Kaaran dhoondo:** upar ki table se
4. **Alag rakho (quarantine):** jab tak theek na ho, PR ko block na kare, **par ticket aur owner ke saath**
5. **Theek karke wapas laao**

**Retry pe sahi soch:** retry bukhar ki goli hai, ilaaj nahi. Aur kabhi-kabhi "flaky" test asli bug dikha raha hota hai: app me hi race condition hai jo user ko bhi kabhi-kabhi milti hai.

**Kaise poocha jata hai:** "What is a flaky test? How do you handle it?" / "Tell me about a flaky test you fixed."

**Bolne wala jawab**
> "A flaky test passes and fails without any code change. It is dangerous because the team stops trusting the suite. First I run it many times to confirm it, then I check the trace and network logs. The usual causes are timing, shared test data, test order or an unstable external service. I fix the cause: retrying assertions in place of sleeps, separate data for each test, or mocking. I use retries only as a temporary step, because they can hide a real bug."

---

## 21. Test isolation, fixtures, parallel run aur trace 🔥🔥

Fixture ka syntax Q37 aur Q46 me hai.

**Samjho: Isolation**

Har test ek **naye kiraaye ke kamre** jaisa hona chahiye: khaali mile, aur jaate waqt saaf. Test A ne cart me pizza daala, Test B "khaali cart" check kar raha hai. Same user hua to B fail. A ke bina akela chalao to pass. Yahi isolation ki kami hai.

Playwright har test ko naya **BrowserContext** deta hai (alag cookies). Par **dhyan do**: browser alag hai, **database wahi hai**. Isliye data bhi alag banana padta hai.

**Fixture** wahi kamra taiyaar karta hai: `yield` se pehle taiyaari, baad me safai.

**Scope ka asli sawal:** "Login fixture ko session scope me rakhoge?"
- **function:** har test naya. Surakshit, thoda slow.
- **session:** ek baar. Tez, par koi test use bigaad de to baaki sab fail.
- Achha rasta: login **state** ek baar banao (session), par page aur cart data har test ka naya (function).

**Parallel:** `pytest -n 4` se 4 worker. Tabhi chalega jab tests isolated hon. **Sharding** = tests ko kai **machines** me baantna.

**Trace viewer:** test ka CCTV. CI me fail hua, aapke laptop pe pass. Trace kholo, har step ka screen, network aur console dekho.

**Kaise poocha jata hai:** "How do you keep tests independent?" / "Test passes locally but fails in CI, what do you do?"

**Bolne wala jawab**
> "Each test should create its own data and should not depend on another test. Playwright gives every test a new browser context, so cookies are separate, but the database is shared, so I create unique users or orders through the API. If a test passes locally and fails in CI, I open the trace first, then compare the differences: headless mode, slower machine, timezone, environment variables, test data and parallel execution."

---

# Part D: API testing

## 22. API testing: kya check karein 🔥🔥🔥

**Samjho**

API waiter hai. Aap (app) order dete ho, waiter kitchen (server) tak le jaata hai aur khaana (response) laata hai. API testing me screen ke bina **seedha waiter se baat** karte ho.

**Fayda:** tez, stable, UI banne se pehle ho sakti hai, aur wo cheez bhi check hoti hai jo UI rok deta hai. UI me -5 quantity daalne nahi dega, par API pe koi bhi seedha bhej sakta hai.

**Kisi bhi API ko test karne ka formula: "S-B-H-T-N-D"**

`POST /orders` pe:

| | Kya | Example |
|---|---|---|
| **S** | Status code | 201 |
| **B** | Body: values + schema (field aur type) | `total` 450 hai, number hai |
| **H** | Headers | `Content-Type: application/json` |
| **T** | Time | 1 second se kam |
| **N** | Negative | bina token 401, quantity 0 pe 400, doosre ka order 403 |
| **D** | Database/asar | Order sach me bana? `GET /orders/{id}` se dekho |

**Status codes jo confuse karte hain:**
- **401:** main tumhe **pehchanta nahi** (token nahi/galat)
- **403:** pehchanta hoon, par **ijaazat nahi**
- **400:** request hi galat hai (field missing). Kuch APIs iske liye **422** deti hain
- **404** nahi mila, **409** takraav (duplicate email)
- **500** server ki galti. Galat input pe 500 aaye to **wo bug hai**, 400 aana chahiye tha

**Idempotent:** ek hi request baar-baar bhejne se server ki haalat wahi rahe jo ek baar me hoti. GET, PUT, DELETE idempotent hain. POST aam taur pe nahi, isliye double click se do order ban sakte hain. **Ye zaroor test karo.** PATCH ki guarantee nahi hoti.

**Python me:**

```python
import pytest
import requests

BASE = "http://localhost:5000"

@pytest.fixture
def token():
    r = requests.post(f"{BASE}/login", json={"user": "rk", "password": "secret"}, timeout=5)
    assert r.status_code == 200
    return r.json()["token"]

def auth(token):
    return {"Authorization": f"Bearer {token}"}

def test_create_order(token):
    r = requests.post(f"{BASE}/orders", json={"item": "pizza", "quantity": 2},
                      headers=auth(token), timeout=5)
    assert r.status_code == 201                                      # S
    body = r.json()
    assert body["quantity"] == 2 and isinstance(body["id"], int)     # B
    assert "application/json" in r.headers["Content-Type"]           # H
    assert r.elapsed.total_seconds() < 1                             # T
    saved = requests.get(f"{BASE}/orders/{body['id']}", headers=auth(token), timeout=5)
    assert saved.json()["item"] == "pizza"                           # D

@pytest.mark.parametrize("quantity", [0, 11, -1, "abc", None])       # N
def test_bad_quantity(token, quantity):
    r = requests.post(f"{BASE}/orders", json={"item": "pizza", "quantity": quantity},
                      headers=auth(token), timeout=5)
    assert r.status_code == 400

def test_no_token():
    r = requests.post(f"{BASE}/orders", json={"item": "pizza", "quantity": 1}, timeout=5)
    assert r.status_code == 401
```

Ye tests chalane ke liye aisi API chahiye. **Aapko Django aata hai, to ek chhoti orders API bana kar ye tests us pe likho.** Yahi aapka sabse achha project banega.

### Postman me yahi kaam 🔥

- **Collection:** requests ka folder
- **Environment:** `{{base_url}}`, `{{token}}` jaise variables. QA se staging badalna ho to bas environment badlo
- **Tests (post-response script):** JavaScript me check
  ```javascript
  pm.test("status 201", () => pm.response.to.have.status(201));
  const body = pm.response.json();
  pm.test("quantity 2", () => pm.expect(body.quantity).to.eql(2));
  pm.environment.set("orderId", body.id);   // agli request me use: request chaining
  ```
- **Collection Runner:** poora collection, CSV/JSON data ke saath
- **Newman:** Postman collection ko command line/CI me chalana

**Kab kya?** Postman: jaldi se API samajhna aur explore karna. Python + pytest: bada, version control wala regression suite.

**Kaise poocha jata hai:** "How do you test an API?" / "What do you validate in a response?" / "401 vs 403?"

**Bolne wala jawab**
> "First I read the API document and try the request in Postman. Then I automate it with pytest and requests. I check the status code, the response body and schema, headers and response time. I add negative cases like a missing token, invalid data and another user's data. Finally, I confirm the real effect, for example by calling GET after POST or checking the database, because a 201 response alone does not prove that the order was saved correctly."

**Follow-up: "Login API me 10,000 character ka password bheja, kaunsa code?"**
Swiggy ke ek candidate ne 400 kaha, interviewer ko 401 chahiye tha. Sahi tareeka: soch bolo. "Agar API length validate karti hai to 400. Agar sirf credentials match karti hai to 401. Main API ka document dekhunga. 500 kisi haal me nahi aana chahiye."

---

## 23. Auth, contract testing aur API + UI saath me 🔥

**Authentication vs Authorization**
- **Authentication:** tum **kaun** ho? (login) → fail pe 401
- **Authorization:** tumhe **kya karne ki ijaazat** hai? → fail pe 403

Office ka example: gate pe ID card dikhana authentication hai. Server room ka darwaza sirf kuch logon ke card se khulna authorization hai.

**JWT 3 hisse:** `header.payload.signature`. Payload sirf **encoded** hai, encrypted nahi, koi bhi padh sakta hai. Isliye usme password mat rakho. Signature se pata chalta hai ki kisi ne badla to nahi.

**JWT ke test cases:** bina token, expired token, badla hua token, doosre user ka token, logout ke baad purana token (jawab design pe depend karta hai).

**Contract testing:** frontend aur backend ka **samjhauta** ki response kaisa dikhega. Backend ne chupke se `total` ko `total_amount` kar diya to frontend toota. Contract test ye pehle pakadta hai. Halka roop: JSON schema check. Tool ka naam: Pact.

**API + UI saath me (senior jaisi soch):**

Test karna hai: "Order history me order dikhta hai". UI se login, search, cart, payment karke order banane me 40 second. **API se order banao (lagbhag 1 second), UI me sirf history dekho.**

```python
import requests
from playwright.sync_api import Page, expect

BASE = "http://localhost:5000"

def test_order_shows_in_history(page: Page):
    # Setup API se: tez aur stable
    r = requests.post(f"{BASE}/login", json={"user": "rk", "password": "secret"}, timeout=5)
    headers = {"Authorization": f"Bearer {r.json()['token']}"}
    r = requests.post(f"{BASE}/orders", json={"item": "biryani", "quantity": 1},
                      headers=headers, timeout=5)
    order_id = r.json()["id"]

    # Asli check UI se
    page.goto(f"{BASE}/history")
    expect(page.get_by_test_id(f"order-{order_id}")).to_contain_text("biryani")
```

*(Example chhota rakhne ke liye history page pe login nahi hai. Asli app me `storage_state` lagega, Q28 dekho.)*

**Bolne wala jawab**
> "Authentication checks who you are and authorization checks what you are allowed to do, so 401 and 403 need separate tests. In UI tests I prepare data through the API, because it is faster and more stable, and I use the UI only for the part I really want to test."

---

# Part E: CI/CD, metrics aur AI

## 24. CI/CD me testing 🔥🔥🔥

YAML ka poora example purani file ke Q50 me hai.

**Samjho**

Bina CI: 5 developers 2 hafte alag-alag code likhte hain, aakhri din jodte hain, sab toot jata hai.

- **CI (Continuous Integration):** har chhota change turant main code me, aur har baar tests apne aap chalte hain.
- **Continuous Delivery:** code hamesha release ke layak. Release ka button **insaan** dabata hai.
- **Continuous Deployment:** sab pass hua to **apne aap** production me.

```
Code push → Build → Lint + Unit → API tests → Smoke UI → Staging deploy → Regression → Production → Smoke
            |--------- PR pe, 10 min ke andar --------|              |-- raat ko / release se pehle --|
```

**Do soch jo achha jawab banati hain:**
1. **Tez feedback pehle.** Unit test 1 minute me fail hua to 30 minute ka UI suite chalane ka matlab nahi.
2. **Quality gate:** shart poori nahi to merge band. Jaise "smoke 100% pass".

**GitHub Actions ke shabd:** *workflow* (poori file), *trigger/on* (kab chale), *job* (ek machine pe kaam), *step* (ek command), *runner* (machine), *secret* (password chhupa ke), *artifact* (report/trace save karna), *matrix* (kai browser/version ek saath).

**Password kahan rakhoge?** Code me kabhi nahi. GitHub Secrets → environment variable → `os.environ["TEST_PASSWORD"]`.

**Docker ek line me:** app aur uski saari zarooratein ek dibbe me, taaki laptop aur CI me same chale.

**Kaise poocha jata hai:** "How are your tests integrated in CI/CD?" / "What happens when a test fails in the pipeline?"

**Bolne wala jawab**
> "On every pull request, GitHub Actions installs dependencies, runs lint and API tests, and then a small Playwright smoke suite. If anything fails, the pull request cannot be merged. The full regression runs every night. For failures, the pipeline uploads the report and the Playwright trace, so I can debug without running it again. Passwords are stored in secrets, never in the code."

**Follow-up: "Pipeline 1 ghanta leti hai, kaise kam karoge?"**
Parallel/sharding, UI ko API level pe laana, PR pe sirf smoke, dependencies cache karna, sabse slow 10 tests dekhna.

---

## 25. Test metrics 🔥🔥🔥

*(Meri saari 7 lists me aaya, par wahan zyada tar senior level ke sawalon me. 0-2 saal ke liye ye 4 kaafi hain.)*

- **Defect leakage:** jo bug testing se nikal ke production pahuncha. Ek aam formula: production bugs ÷ (testing me mile + production bugs) x 100. *45 testing me, 5 production me: 5/50 = 10%.* Teams formula thoda alag rakhti hain.
- **Pass rate:** kitne pass. Akela ye dhokha de sakta hai: 95% pass, par bacha hua 5% payment ka ho to?
- **Requirement coverage:** kitni requirements ke test hain
- **Flaky rate:** kitne tests bina wajah fail

**Bolne wala jawab**
> "The most useful metric for me is defect leakage, because it shows what our testing missed. I also look at requirement coverage, flaky rate and the time the suite takes. I don't use the number of test cases as a quality measure, because a thousand weak tests can still miss a payment bug."

---

## 26. AI aur testing 🔥🔥

7 me se 4 lists me AI ka sawal tha, isliye chhota jawab taiyaar rakho.

**Samjho do alag baatein:**
1. **AI se testing:** AI test ideas, test data, code draft de sakta hai. **Aap check karte ho**, kyunki AI galat assertion likh sakta hai jo hamesha pass ho.
2. **AI ki testing:** chatbot har baar alag jawab deta hai, to exact match nahi chalega. Check karo: zaroori baat hai? galat jaankari to nahi? seema me hai? Ek test set banao aur score dekho.

**Kharab assertion pehchano:** `assert response is not None` lagbhag hamesha pass hoga. Test ka test: **code jaan-boojh ke todo, test fail hona chahiye.**

**Bolne wala jawab**
> "I use AI as an assistant to suggest edge cases, create test data and write first drafts. But I review everything, especially assertions, because AI can write a test that passes without checking anything useful. I also never paste customer data or secrets into an AI tool."

---

# Part F: Scenario sawal aur unka formula

## 27. "Is cheez ko kaise test karoge?" 🔥🔥🔥

Login page, WhatsApp chat, pen, lift, cart: sab isi formula se.

### Formula: "Q-F-N-U-S-P"

| | Kadam | Kya bolna hai |
|---|---|---|
| **Q** | **Questions** | Pehle 2-3 sawal poocho. *Yahi sabse zyada log bhoolte hain* |
| **F** | Functional | Sahi raasta |
| **N** | Negative + boundary | Galat, khaali, kinaara |
| **U** | UI/usability + devices | Chhoti screen, keyboard, screen reader |
| **S** | Security | Doosre ka data, injection |
| **P** | Performance + network | Zyada log, slow net |

Aakhir me: **"Inme se main pehle ye 3 automate karunga, kyunki..."** Isse aap SDET lagte ho.

### Poora example: Login page

**Q:** "Login email se hai ya phone se? Kitni galat koshish pe lock hota hai? Google login bhi hai?"

- **F:** sahi email+password se dashboard khule. Logout ke baad back button se andar na jaye. "Remember me" kaam kare.
- **N:** galat password, khaali field, email ke aage-peeche space, 1000 character ka password, 5 galat koshish pe lock (boundary: 4, 5, 6).
- **U:** Enter se login ho, Tab ka order sahi ho, password chhupa dikhe, mobile pe theek.
- **S:** "Email or password is incorrect" aaye, **"Email not found" nahi**, warna hacker ko pata chal jayega kaunsa email hai. HTTPS. SQL injection. Password URL ya logs me na aaye.
- **P:** 1000 log ek saath, slow 3G pe button do baar dabaya.

**Automate:** valid login (UI, smoke), galat credentials ke saare combination (API, parametrize), lock (API).

### Khud practice karo

**WhatsApp chat** (Swiggy me aaya). Pehle khud 5 minute likho, phir milao:
- Q: one-to-one ya group? Media bhi?
- F: message bheja, single tick, double tick, blue tick
- N: khaali message, bahut lamba, emoji, block kiya hua user
- U: lambi chat scroll, dark mode, Hindi/Urdu text
- S: end-to-end encryption, blocked user kuch na dekh sake
- P: net band me message bheja, net aate hi jaye, **order wahi rahe, do baar na jaye**

**Bolne wala pehla vaakya (hamesha yahi se shuru karo)**
> "Before I write test cases, I would like to ask two or three questions to understand the requirement."

---

## 28. Mushkil situation wale sawal 🔥🔥🔥

Formula: **Shaant raho → Fact batao → Options do → Faisla sahi insaan kare → Seekh**

**a) "Release se 1 ghanta pehle critical bug mila." 🔥🔥🔥**
> "First I reproduce it quickly and check the impact: which users, how often, and is there a workaround. Then I immediately inform the lead, developer and product owner with proof. I give options: fix and retest, turn the feature off, or delay the release. The final decision is the product owner's, but I clearly state the risk. After that I add a test so we catch it earlier next time."

Galti: "Main release rok dunga." Tester risk batata hai, faisla akela nahi leta.

**b) "5 din ka kaam, 2 din mile." 🔥🔥🔥**
> "I prioritise by risk. First the flows linked to money and data, then the recently changed areas, then the rest. I run existing automation in parallel. I tell the team clearly what will not be tested, so it is a known risk and not a surprise."

**c) "Requirement saaf nahi hai." 🔥🔥🔥**
> "I write down my questions and assumptions and confirm them with the product owner. Meanwhile I start with what is clear, look at similar features, and do exploratory testing. I share example cases, such as 'if the coupon expires during checkout, what should happen?', because examples bring out missing requirements quickly."

**d) "Production me bug aa gaya jo aapne miss kiya." 🔥**
> "First I help fix it: reproduce it, find the impact, and verify the fix. Then I check why we missed it: missing requirement, missing test case or a different environment. I add a regression test and improve the process. I take responsibility without blaming anyone."

**e) "Sabse mushkil bug batao." 🔥**
STAR me bolo: **S**ituation (kahan), **T**ask (aapka kaam), **A**ction (aapne kya kiya, 60% time yahin), **R**esult (nateeja). Apne asli kaam ka ek bug abhi chuno aur likh lo. Developer ke roop me theek kiya hua bug bhi chalega.

---

# Part G: Interview jeetne ka tareeka

## Apna project kaise samjhayein (90 second)

Khaali jagah apni **sachchi** jaankari se bharo:

> "I built an automation framework for **[app ka naam]**, which is **[ek line me app kya karti hai]**.
> I used **Python, pytest and Playwright** with the Page Object Model.
> It has **[number]** UI tests and **[number]** API tests. I kept most checks at API level because they are faster.
> Test data is created through **[API / fixture]**, so tests are independent.
> Everything runs in **GitHub Actions** on each push, and the trace is saved when a test fails.
> The hardest problem was **[ek asli dikkat]**. I solved it by **[kya kiya]**.
> Next, I would like to add **[ek sudhaar]**."

**Is pe aane wale 5 pakke follow-up. Inke jawab likh ke rakho:**
1. Ek test dikhao aur line by line samjhao
2. Ye locator kyun chuna?
3. Test data kahan se aata hai, aur baad me saaf kaise hota hai?
4. Sabse mushkil kya tha?
5. Dobara banate to kya alag karte?

## Jawab na aata ho to: "J-S-P"

1. **J, Jaana hua bolo:** "I haven't used Kafka in a project, but I know it is a messaging system where services send and receive events."
2. **S, Soch dikhao:** "To test it, I would send an event and check that the consumer processed it, and only once."
3. **P, Poora karne ka raasta:** "I would confirm the details in the documentation."

Seedha "I don't know" bolke chup mat ho, aur **jhooth kabhi mat bolo**. Agla sawal usi pe aayega.

## Theory ka jawab dene ka dhaancha

**Matlab (1 line) → KhanaApp jaisa example → maine kahan use kiya / kab use karunga.** 30 second, phir ruk jao. Interviewer ko aur chahiye to wo poochega.

---

# 2 hafte ka plan (roz 2 ghante)

Roz ka dhaancha: **50 min** concept padho → **40 min** haath se code → **30 min** jawab zor se bolo aur phone me record karke suno.

| Din | Concept | Haath se |
|---|---|---|
| 1 | 1, 2, 3 | Apni pasand ki app ke 5 functional + 5 non-functional test likho |
| 2 | 4, 5, 6 | Usi app ka smoke suite (8 tests) kaagaz pe |
| 3 | 7, 8 | BVA wala code chalao, phir `< 10` karke todo |
| 4 | 9, 10 | Kisi website pe 2 asli bug dhoondo, report likho |
| 5 | 11, 12, 13 | 3 SQL query (purani file Q1, Q4, Q5) |
| 6 | 27 | Login aur cart ke test cases, bolke |
| 7 | **Revision** | Concept 3-10 bina dekhe bolo. Jahan atke wahi dobara |
| 8 | 16, 17, 18 | Playwright project shuru: LoginPage + 2 tests |
| 9 | 19, 20, 21 | 3 aur tests, ek flaky bana ke theek karo |
| 10 | 14, 22, 23 | Chhoti Django orders API + 6 API tests. Django REST ka itna hi revision kaafi |
| 11 | 24 | GitHub Actions pipeline, trace upload |
| 12 | 15, 25, 26 | README likho, 2 SQL + 2 DSA sawal |
| 13 | 28 + Project script | 90 second ka project jawab record karo |
| 14 | **Mock interview** | 45 min: 10 theory, 1 "kaise test karoge", 1 coding, 1 SQL, project |

**Interview jaldi aa jaye to (3 din):** Din 1: Concept 3, 4, 5, 7. Din 2: 8, 9, 10, 27. Din 3: 20, 22, 24, project script.

## Interview se ek raat pehle: 60 second revision

- Functional = **kya** karta hai, non-functional = **kaisa** karta hai
- Smoke = build zinda? Sanity = ye hissa theek? Regression = purana toota? Retest = ye bug gaya?
- Severity = kitna nuksaan, priority = kitni jaldi
- 1-10 ka BVA = 0, 1, 10, 11
- Error → defect → failure
- 401 = pehchana nahi, 403 = ijaazat nahi
- Pyramid = neeche zyada, upar kam
- Flaky = timing, data, order, bahar ki service, environment
- Stub = jawab deta hai, mock = jawab + yaad rakhta hai
- "Kaise test karoge" = **pehle sawal poocho**

---

# Frequency ki ginti (kahan se aayi)

**Lists (7):** Internshala, Great Learning, Uncodemy, GUVI, Guru99, startup.jobs, Medium (Suseela). **Real interviews (8):** ek QA Analyst role (Pune, Jan 2026), Coditas, PhonePe, Swiggy (2), Cashfree, Automation Anywhere, Netskope.

Ek topic alag shabdon me poocha gaya ho to bhi gina hai, isliye ginti me thoda mera faisla shaamil hai. Real interview posts aksar chhoti hoti hain, isliye wahan "0" ka matlab "kabhi nahi poocha jata" nahi hai.

| Topic | Lists (7 me se) | Real interview me |
|---|---|---|
| Test metrics | 7 | - |
| Severity vs priority | 6 | QA Analyst |
| Kya automate karein | 6 | - |
| Smoke vs sanity | 5 | Coditas |
| Regression / retesting | 5 | QA Analyst, Coditas |
| Bug life cycle | 5 | - |
| BVA / EP | 5 | QA Analyst |
| STLC | 5 | - |
| Exploratory testing | 5 | - |
| API testing | 5 | Swiggy, Cashfree, Automation Anywhere, Netskope |
| CI/CD | 5 | PhonePe |
| Requirement saaf nahi | 5 | QA Analyst |
| Kam time me testing | 5 | PhonePe |
| Test levels | 4 | Coditas (integration) |
| Scenario vs test case | 4 | QA Analyst, Coditas |
| Flaky tests | 4 | PhonePe |
| Framework design | 4 | Cashfree, Swiggy, PhonePe |
| Test plan / strategy | 4 | PhonePe |
| Load / stress / performance | 4 | PhonePe, Swiggy |
| Release se pehle critical bug | 4 | PhonePe |
| Functional vs non-functional | 4 | - |
| Page Object Model | 4 | - |
| Shift-left | 4 | - |
| Stub / mock | 4 | - |
| AI aur testing | 4 | - |
| "Is page ko kaise test karoge" | 3 | QA Analyst, Swiggy (Cashfree me bhi scenario sawal the) |
| Verification vs validation | 3 | - |
| Bug report | 3 | Coditas |
| Entry/exit criteria, RTM | 3 | - |
| Black/white box | 3 | - |
| Alpha / beta / UAT | 3 | - |
| Test pyramid | 2 | - |

"Kaise test karoge" sirf 3 lists me hai, par real interviews me scenario sawal baar-baar dikhe. Isliye maine use apne faisle se 🔥🔥🔥 diya hai.

## Sources

**Real interviews**
- [QA Analyst, Pune, Jan 2026 (Glassdoor, Greeksoft)](https://www.glassdoor.co.uk/Interview/Greeksoft-Technologies-Interview-Questions-E1123326.htm)
- [Coditas Associate SDET, Oct 2025](https://www.jointaro.com/interviews/companies/coditas/experiences/associate-sdet-india-october-1-2025-accepted-offer-positive-3f2df443/)
- [PhonePe SDET, Jun 2025](https://www.jointaro.com/interviews/companies/phonepe/experiences/software-development-engineer-in-test-sdet-pune-june-1-2025-accepted-offer-positive-c378a04f)
- [Swiggy SDET, Jul 2025](https://www.jointaro.com/interviews/companies/swiggy/experiences/software-development-engineer-in-test-sdet-india-july-1-2025-no-offer-negative-c00c3899) aur [Apr 2025](https://www.jointaro.com/interviews/companies/swiggy/experiences/software-development-engineer-in-test-sdet-india-april-1-2025-declined-offer-positive-1241e3fe)
- [Cashfree SDET-1, Sep 2024](https://www.jointaro.com/interviews/companies/cashfree/experiences/sdet-1-india-september-1-2024-accepted-offer-positive-a6d009e6/)
- [Automation Anywhere SDET, Jun 2025](https://www.jointaro.com/interviews/companies/automation-anywhere/experiences/software-development-engineer-in-test-sdet-bengaluru-karnataka-june-1-2025-declined-offer-positive-895b7892/)
- [Netskope SDET, Jun 2024](https://www.jointaro.com/interviews/companies/netskope/experiences/software-development-engineer-in-test-sdet-india-june-5-2024-no-offer-positive-d7829f22)

**Question lists**
- [Internshala](https://internshala.com/blog/manual-testing-interview-questions/), [Great Learning](https://www.mygreatlearning.com/blog/software-testing-interview-questions/), [Uncodemy](https://uncodemy.com/interview-questions/software-testing), [GUVI](https://www.guvi.in/blog/manual-testing-interview-questions-and-answers/), [Guru99 SDET](https://www.guru99.com/sdet-interview-questions.html), [startup.jobs SDET](https://startup.jobs/interview-questions/sdet), [Medium, Suseela](https://medium.com/@suseela.qa19/sdet-qa-automation-manual-interview-questions-e92634b3f6de)
- Playwright: [InterviewBit](https://www.interviewbit.com/playwright-interview-questions-answers/), [TestDino](https://testdino.com/blog/playwright-interview-questions-answers-2026)

**Theory**
- [ISTQB Foundation Level syllabus v4.0.1 (PDF)](https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf)
