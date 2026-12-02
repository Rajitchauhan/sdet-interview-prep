# TC-01: Checkout navigation
# 1. auth_page fixture se login karo.
# 2. Sauce Labs Backpack cart mein add karo.
# 3. Shopping cart open karo.
# 4. Checkout click karo.

from playwright.sync_api import expect

def test_checkout_navigate(auth_page):
    product_item = auth_page.locator(".inventory_item")
    product_item.filter(has_text="Sauce Labs Backpack").get_by_role("button" , name="Add to cart").click()
    
    auth_page.locator(".shopping_cart_link").click() 

    cart_footer = auth_page.locator(".cart_footer")
    cart_footer.get_by_role("button" , name="Checkout").click()
    
    # 👇 Final Validation: वेरिफाई करें कि सही पेज और हेडिंग लोड हुई है
    expect(auth_page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")
   
   #First Name, Last Name aur Zip/Postal Code fields visible hon.
    form_group = auth_page.locator(".form_group")
    
    first_name = form_group.get_by_placeholder("First Name")
    expect(first_name).to_be_visible()
    
    last_name = form_group.get_by_placeholder("last name")
    expect(last_name).to_be_visible()
    
    zip_code = form_group.get_by_placeholder("Zip/Postal Code")
    expect(zip_code).to_be_visible()
    

# TC-02: Checkout information submission
# 1. Backpack cart mein add karo.
# 2. Checkout Information page par jao.
# 3. Details fill karo:
#    - First Name: Rajit
#    - Last Name: Chauhan
#    - Zip Code: 282001
# 4. Continue click karo.


# Checkout Overview page open ho.
# Backpack visible ho.
# Price   $29.99 ho.
    

def test_checkout(auth_page):
    product_item = auth_page.locator(".inventory_item")
    product_item.filter(has_text="Sauce Labs Backpack").get_by_role("button" , name="Add to cart").click()
    
    auth_page.locator(".shopping_cart_link").click() 

    cart_footer = auth_page.locator(".cart_footer")
    cart_footer.get_by_role("button" , name="Checkout").click()
    
    expect(auth_page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")
       
    #First Name, Last Name aur Zip/Postal Code fields visible hon.
    form_group = auth_page.locator(".form_group")
        
    form_group.get_by_placeholder("First Name").fill("Rajit")
    form_group.get_by_placeholder("last name").fill("Chauhan")
    form_group.get_by_placeholder("Zip/Postal Code").fill("282001")
    
    checkout = auth_page.locator(".checkout_buttons")
    checkout.get_by_role("button" , name="Continue").click()
    
    # 2. Backpack visible ho & 3. Price $29.99 ho
    overview_item = auth_page.locator(".cart_item").filter(has_text="Sauce Labs Backpack")
    expect(overview_item.locator(".inventory_item_name")).to_be_visible()
    expect(overview_item.locator(".inventory_item_name")).to_have_text("Sauce Labs Backpack")
    expect(overview_item.locator(".inventory_item_price")).to_have_text("$29.99")
    
    
    
# Is test mein 3 independent scenarios implement karo:
# Scenario	         Input	             Expected error
# Empty first name	 First Name blank	 First Name is required
# Empty last name	 Last Name blank	 Last Name is required
# Empty postal code	 Postal Code blank	 Postal Code is required

# Har scenario mein:
# - Cart mein product add karo.
# - Checkout Information page par jao.
# - Required field blank rakho.
# - Continue click karo.
# - Expected error message verify karo.
# - User Checkout Overview par navigate nahi hona chahiye.
  
def test_checkout_form_firstname_empty(auth_page):
    product_item = auth_page.locator(".inventory_item")
    product_item.filter(has_text="Sauce Labs Backpack").get_by_role("button" , name="Add to cart").click()
    auth_page.locator(".shopping_cart_link").click() 
    cart_footer = auth_page.locator(".cart_footer")
    cart_footer.get_by_role("button" , name="Checkout").click()
    expect(auth_page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")
    
    form_group = auth_page.locator(".form_group")
    
    form_group.get_by_placeholder("First Name").fill("")
    form_group.get_by_placeholder("last name").fill("Chauhan")
    form_group.get_by_placeholder("Zip/Postal Code").fill("282001")
    checkout = auth_page.locator(".checkout_buttons")
    checkout.get_by_role("button" , name="Continue").click()
    error_msg = auth_page.locator('[data-test="error"]')
    expect(error_msg).to_be_visible()
    expect(error_msg).to_contain_text("First Name is required")
    expect(auth_page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")
 
def test_checkout_form_lastname_empty(auth_page):
    product_item = auth_page.locator(".inventory_item")
    product_item.filter(has_text="Sauce Labs Backpack").get_by_role("button" , name="Add to cart").click()
    auth_page.locator(".shopping_cart_link").click() 
    cart_footer = auth_page.locator(".cart_footer")
    cart_footer.get_by_role("button" , name="Checkout").click()
    expect(auth_page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")
    
    form_group = auth_page.locator(".form_group")
    
    form_group.get_by_placeholder("First Name").fill("Rajit")
    form_group.get_by_placeholder("last name").fill("")
    form_group.get_by_placeholder("Zip/Postal Code").fill("282001")
    checkout = auth_page.locator(".checkout_buttons")
    checkout.get_by_role("button" , name="Continue").click()
    error_msg = auth_page.locator('[data-test="error"]')
    expect(error_msg).to_be_visible()
    expect(error_msg).to_contain_text("Last Name is required")
    expect(auth_page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")

def test_checkout_form_zipname_empty(auth_page):
    product_item = auth_page.locator(".inventory_item")
    product_item.filter(has_text="Sauce Labs Backpack").get_by_role("button" , name="Add to cart").click()
    auth_page.locator(".shopping_cart_link").click() 
    cart_footer = auth_page.locator(".cart_footer")
    cart_footer.get_by_role("button" , name="Checkout").click()
    expect(auth_page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")
    
    form_group = auth_page.locator(".form_group")
    
    form_group.get_by_placeholder("First Name").fill("Rajit")
    form_group.get_by_placeholder("last name").fill("Chauhan")
    form_group.get_by_placeholder("Zip/Postal Code").fill("")
    
    checkout = auth_page.locator(".checkout_buttons")
    checkout.get_by_role("button" , name="Continue").click()
    # data-test="error"
    error_msg = auth_page.locator('[data-test="error"]')
    expect(error_msg).to_be_visible()
    expect(error_msg).to_contain_text("Postal Code is required")
    expect(auth_page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")


# TC-04: Order price calculation
# 1. Backpack aur Bike Light cart mein add karo.
# 2. Checkout information fill karo.
# 3. Overview page par products verify karo.
# Expected calculation:
# Product	Price
# Sauce Labs Backpack	$29.99
# Sauce Labs Bike Light	$9.99
# Item total	$39.98
# Tax (8%)	$3.20
# Total	$43.18

# Verify:
# - Item total.
# - Tax.
# - Grand total.
# Calculation ko Python mein independently verify karna hai, sirf displayed total check nahi karna.

def test_Order_price_cal(auth_page):
    product_item = auth_page.locator(".inventory_item")
    product_item.filter(has_text="Sauce Labs Backpack").get_by_role("button" , name="Add to cart").click()
    product_item.filter(has_text="Sauce Labs Bike Light").get_by_role("button" , name="Add to cart").click()
    auth_page.locator(".shopping_cart_link").click()
    auth_page.get_by_role("button", name="Checkout").click()
    
    # expect(auth_page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")
    form_group = auth_page.locator(".form_group")
        
    form_group.get_by_placeholder("First Name").fill("Rajit")
    form_group.get_by_placeholder("last name").fill("Chauhan")
    form_group.get_by_placeholder("Zip/Postal Code").fill("282001")
    checkout = auth_page.locator(".checkout_buttons")
    checkout.get_by_role("button" , name="Continue").click()
    
    expect(auth_page).to_have_url("https://www.saucedemo.com/checkout-step-two.html")
    
    cart_item = auth_page.locator(".cart_item")
    
    backpack = cart_item.filter(has_text = "Sauce Labs Backpack")
    item = backpack.locator(".inventory_item_name")
    item_pricebar = backpack.locator(".inventory_item_price")
    expect(item).to_have_text("Sauce Labs Backpack")
    expect(item_pricebar).to_have_text("$29.99")
    # print(item_pricebar.inner_text())
    bikelight = cart_item.filter(has_text = "Sauce Labs Bike Light")
    item = bikelight.locator(".inventory_item_name")
    item_pricebar = bikelight.locator(".inventory_item_price")
    expect(item).to_have_text("Sauce Labs Bike Light")
    expect(item_pricebar).to_have_text("$9.99")
    

    summary_info = auth_page.locator(".summary_info")
    item_total = summary_info.locator(".summary_subtotal_label")
    expect(item_total).to_contain_text("Item total: $39.98")
    # print(item_total.inner_text())
    summary_tax_label = summary_info.locator(".summary_tax_label")
    expect(summary_tax_label).to_contain_text("Tax: $3.20")
    summary_total_label = summary_info.locator(".summary_total_label")
    expect(summary_total_label).to_contain_text("Total: $43.18")
    
    #calculate using only pytest
    # item_price = cart_item.locator(".inventory_item_price").all_inner_texts()
    item_price = cart_item.locator(".inventory_item_price").all_inner_texts()
    item_prices = sum (float( price.replace("$" , "")) for price in item_price)
    print(item_prices)
    # print(item_total.inner_text().split())
    total_price = float(item_total.inner_text().split("$")[1])
    print(item_total.inner_text().split("$")[1])
    
    assert item_prices == total_price , "values not equal"
    
    tax = float(summary_tax_label.inner_text().split("$")[1])
    total = float(summary_total_label.inner_text().split("$")[1])
    
    assert (total_price + tax) == total , "total and tax + item val is not equal"
    
# TC-05 requirements
# - Backpack add karo.
# - Cart → Checkout.
# - Information fill karo.
# - Overview par verify karo.
# - Finish click karo.
# - Verify Thank you for your order! heading.
# - Confirmation message verify karo.
# - Checkout complete URL verify karo.
    
def test_confirm_message(auth_page):
    product_item = auth_page.locator(".inventory_item")
    product_item.filter(has_text="Sauce Labs Backpack").get_by_role("button" , name="Add to cart").click()
    auth_page.locator(".shopping_cart_link").click() 
    cart_footer = auth_page.locator(".cart_footer")
    cart_footer.get_by_role("button" , name="Checkout").click()
    expect(auth_page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")
    
    form_group = auth_page.locator(".form_group")
    
    form_group.get_by_placeholder("First Name").fill("Rajit")
    form_group.get_by_placeholder("last name").fill("Chauhan")
    form_group.get_by_placeholder("Zip/Postal Code").fill("123456")
    
    checkout = auth_page.locator(".checkout_buttons")
    checkout.get_by_role("button" , name="Continue").click()
    
    expect(auth_page).to_have_url("https://www.saucedemo.com/checkout-step-two.html")
    
    cart_footer = auth_page.locator(".cart_footer")
    cart_footer.get_by_role("button" , name="Finish").click()
    
    expect(auth_page).to_have_url("https://www.saucedemo.com/checkout-complete.html")
    
    checkout_complete_container = auth_page.locator(".checkout_complete_container")
    expect(checkout_complete_container.locator('[data-test="complete-header"]')).to_have_text("Thank you for your order!")
    
    

