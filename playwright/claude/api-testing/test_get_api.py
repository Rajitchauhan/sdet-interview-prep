# Block 1 Exercise (3 sawaal, ek saath karo)
# 1 - /posts/1 lao. Assert karo: status 200, id == 1, 
# userId == 1, aur title khaali string nahi hai.
#2 -  /comments ko params se postId=1 par filter karo.
# Assert karo: exactly 5 comments aaye, har comment ka postId == 1, aur har email mein @ hai.
# 3 - /posts/0 (exist nahi karta). Assert karo: status 404 aur body khaali dict {} hai.

 
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 10

def test_get_single_post():
    res = requests.get(f"{BASE_URL}/posts/1", timeout=TIMEOUT)
    assert res.status_code == 200, f"Expected 200, got {res.status_code}"

    data = res.json()
    assert data["id"] == 1, f"Expected id=1, got {data['id']!r}"
    assert data["userId"] == 1, f"Expected userId=1, got {data['userId']!r}"
    assert isinstance(data["title"], str) and data["title"].strip(), (
        f"Expected non-empty title, got {data['title']!r}"
    )


def test_comments_filtered_by_post_id():
    params = {"postId": 1}
    res = requests.get(f"{BASE_URL}/comments", params=params, timeout=TIMEOUT)

    assert res.status_code == 200, f"Expected 200, got {res.status_code}"

    comments = res.json()  # No [:5] slice! Real count verify karna hai
    assert len(comments) == 5, f"Expected 5 comments for postId=1, got {len(comments)}"

    for comment in comments:
        assert comment["postId"] == 1, (
            f"Comment {comment['id']} expected postId=1, got {comment['postId']!r}"
        )
        assert "@" in comment["email"], (
            f"Comment {comment['id']} has invalid email: {comment['email']!r}"
        )


def test_get_nonexistent_post():
    res = requests.get(f"{BASE_URL}/posts/0", timeout=TIMEOUT)

    assert res.status_code == 404, f"Expected 404, got {res.status_code}"
    assert res.json() == {}, f"Expected empty dict {{}}, got {res.json()!r}"

