from playwright.sync_api import expect
from pages.inventory_page import InventoryPage

def test_add_product(auth_page):
    inventory = InventoryPage(auth_page)
    inventory.add_product_to_cart("Sauce Labs Backpack")
    expect(inventory.cart_badge).to_have_text("1")
    
def test_remove_product(auth_page):
    inventory = InventoryPage(auth_page)
    inventory.add_product_to_cart("Sauce Labs Backpack")
    inventory.remove_product_to_cart("Sauce Labs Backpack")
    expect(inventory.cart_badge).to_have_count(0)
    
def test_sort_product(auth_page):
    inventory = InventoryPage(auth_page)
    inventory.sort_products("lohi")
    all_prices = inventory.all_item_prices.all_inner_texts()
    # print(all_prices)
    sort_prices = [float(price.replace("$" , "")) for price in all_prices]
    assert sort_prices == sorted(sort_prices) , f"all are not in sorted order"
    
    