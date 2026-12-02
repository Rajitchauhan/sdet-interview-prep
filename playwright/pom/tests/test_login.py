from playwright.sync_api import Page , expect
from pages.LoginPage import LoginPage
import pytest 

def test_login(page:Page):
    login_page = LoginPage(page) 
    login_page.login("standard_user", "secret_sauce")

    # 3. Assert: चेक करें कि लॉगिन सफल हुआ
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.locator(".title")).to_have_text("Products")
    

@pytest.mark.parametrize("username , password, error" ,
        [
            ("invalid_user" , "secret_sauce" , "Username and password do not match") , 
            ("standard_user" , "wrong_pass" , "Username and password do not match") , 
            ("locked_out_user" , "secret_sauce" , "Epic sadface: Sorry, this user has been locked out.") , 
            ("" , "secret_sauce" , "Username is required") , 
            ("standard_user" , "" , "Password is required") , 
        ])  
def test_negative_login(page:Page , username , password , error):
    login_page = LoginPage(page)
    login_page.login(username , password)
    
    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_contain_text(error)
  