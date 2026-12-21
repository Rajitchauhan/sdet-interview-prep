from playwright.sync_api import Page  , expect 

def test_somethings(page:Page):
    page.goto("https://the-internet.herokuapp.com/dynamic_controls")
    page.get_by_role("button", name="Enable").click()
    page.get_by_role("textbox").fill("hello")      # input कुछ सेकंड बाद enabled होता है