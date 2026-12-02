from playwright.sync_api import Page , expect
import pytest 
from pages.LoginPage import LoginPage

@pytest.fixture
def auth_page(page:Page):
    LoginPage(page).login("standard_user" , "secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    return page
