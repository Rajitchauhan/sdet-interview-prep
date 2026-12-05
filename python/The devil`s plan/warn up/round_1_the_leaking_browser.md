# 🧪 ROUND 1: WARM-UP --- The Leaking Browser

> **Mode:** Refactoring & Special Methods\
> **Role:** SDET\
> **Difficulty:** 🟢 Warm-up\
> **Mission:** Stop browser leaks without writing `try...finally` in the
> test.

------------------------------------------------------------------------

## 🎬 The Scene

You are an SDET. A junior developer, **Aarav**, has created a custom
`BrowserSession` class to run tests.

There is a serious problem: whenever an `AssertionError`, runtime bug,
or another exception occurs in the middle of a test, the `close()`
method never runs.

The result? **50 Chrome browsers remain open in the CI/CD background**,
RAM gets exhausted, and the server crashes.

```{=html}
<details>
```
```{=html}
<summary>
```
🧩 Aarav's current code --- inspect the bug
```{=html}
</summary>
```
``` python
class BrowserSession:
    def __init__(self, browser_name):
        self.browser_name = browser_name
        print(f"Launching {self.browser_name}...")

    def open_url(self, url):
        print(f"Navigating to {url}")
        if "broken" in url:
            raise RuntimeError("Page crashed!")

    def close(self):
        print(f"Closing {self.browser_name}...")

# Test execution
session = BrowserSession("Chrome")
session.open_url("https://example.com/broken")
session.close()  # This line never executes!
```

```{=html}
</details>
```
## 🚨 Your Mission

Upgrade `BrowserSession` so that cleanup happens automatically, even if
the code inside the test raises an exception.

### 🏆 Win Conditions

-   [ ] **+2 Pieces --- Clean structure:** Implement the correct Python
    special methods so the class supports:

    ``` python
    with BrowserSession("Chrome") as session:
        session.open_url("https://example.com")
    ```

-   [ ] **+1 Bonus Piece --- Correct exception behavior:** If
    `open_url()` raises an exception, the browser must still close, and
    the original exception must continue propagating. Do **not**
    silently swallow the error.

-   [ ] **Production mindset:** Keep the test code free from
    `try...finally`.

------------------------------------------------------------------------

## 🛠️ Your Task

### Part A --- Refactor the class

Complete the class below. Add the required dunder methods and decide
what each method should return.

``` python
class BrowserSession:
    def __init__(self, browser_name):
        self.browser_name = browser_name
        print(f"Launching {self.browser_name}...")

    def open_url(self, url):
        print(f"Navigating to {url}")
        if "broken" in url:
            raise RuntimeError("Page crashed!")

    def close(self):
        print(f"Closing {self.browser_name}...")

    # TODO: Add the required special methods here
```

### Part B --- Use the context manager

Write the test-side code using `with`. Do not add `try...finally`.

``` python
# TODO: Use BrowserSession with a normal URL

# TODO: Use BrowserSession with a broken URL
```

### Part C --- Prove the bonus

Your implementation should produce behavior equivalent to this:

**Successful execution**

``` text
Launching Chrome...
Navigating to https://example.com
Closing Chrome...
```

**Exception during execution**

``` text
Launching Chrome...
Navigating to https://example.com/broken
Closing Chrome...
Traceback (most recent call last):
    ...
RuntimeError: Page crashed!
```

> The traceback is expected in the second case. The important point is
> that cleanup happens **before** the exception escapes the `with`
> block.

------------------------------------------------------------------------

## 🧠 Think Like an SDET

Before coding, think through these questions:

1.  Which special method is called when execution enters a `with` block?
2.  What should that method return, and why?
3.  Which special method is responsible for cleanup when the block
    exits?
4.  Does the cleanup method run when the block exits normally, and when
    an exception occurs?
5.  How can you ensure the original exception is not suppressed?

Write your reasoning in your own words:

> **My logic:**\
> ...

------------------------------------------------------------------------

## 🔍 Constraints

-   ❌ Do not use `try...finally` in the test code.
-   ❌ Do not catch the `RuntimeError` just to hide it.
-   ❌ Do not make the exception disappear.
-   ✅ Use Python's context-manager protocol.
-   ✅ Keep `close()` as the single cleanup operation.
-   ✅ Make sure the class works with the `with` statement.

------------------------------------------------------------------------

## 📝 Submission Template

Copy this section into your answer and fill it in.

### 1. Final `BrowserSession` class

``` python
# Paste your completed class here
```

### 2. Test usage

``` python
# Paste both with-block examples here
```

### 3. Explain the flow

-   **Entry method:**
-   **What it returns:**
-   **Exit method:**
-   **How the exception is handled:**
-   **Why the exception still reaches pytest:**

### 4. Self-review

-   [ ] Normal execution closes the browser.
-   [ ] Exception execution also closes the browser.
-   [ ] The original exception is not suppressed.
-   [ ] No `try...finally` is written in the test.

------------------------------------------------------------------------

## 🕵️ Optional Hint --- Open only if you're stuck

```{=html}
<details>
```
```{=html}
<summary>
```
💡 Hint 1 --- Think about Python's context-manager protocol
```{=html}
</summary>
```
The `with` statement uses two special methods: one for entering the
block and one for leaving it. Search your Python knowledge for
`__enter__` and `__exit__`.

```{=html}
</details>
```
```{=html}
<details>
```
```{=html}
<summary>
```
💡 Hint 2 --- The important return value
```{=html}
</summary>
```
The exit method receives exception information. Its return value
controls whether an exception is suppressed. Think carefully about what
`False` means here.

```{=html}
</details>
```
```{=html}
<details>
```
```{=html}
<summary>
```
💡 Hint 3 --- Cleanup responsibility
```{=html}
</summary>
```
The exit method should call `self.close()`. You do not need to manually
call `close()` after the `with` block.

```{=html}
</details>
```

------------------------------------------------------------------------

## 🎯 Real-World SDET Note

This pattern is useful whenever a test owns a resource that must be
released:

-   Browser sessions
-   Database connections
-   Files
-   API clients with open connections
-   Temporary resources

In real Playwright automation, the framework's fixtures often manage
browser and context lifecycles for you. A custom context manager is
still valuable when you build your own resource wrapper or need
deterministic cleanup around a specific operation.

------------------------------------------------------------------------

## 🏁 Round Complete?

-   [ ] I have submitted the code.
-   [ ] I can explain `__enter__` and `__exit__` without memorizing.
-   [ ] I understand why returning `False` preserves the exception.

**Reward target:** `+2 Pieces` for the correct context-manager
structure, plus `+1 Bonus Piece` for cleanup without suppressing the
exception.

> **Rule:** Don't look for the final solution yet. Submit your
> implementation first. Your code will be reviewed for correctness,
> exception behavior, design quality, and production readiness.
