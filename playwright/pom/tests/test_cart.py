import re
from playwright.sync_api import Page, expect
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def test_added_item_shows_in_cart(auth_page: Page):
    inventory = InventoryPage(auth_page)
    product_name = inventory.all_item_names.first.inner_text()
    inventory.add_product_to_cart(product_name)
    auth_page.locator(".shopping_cart_link").click()

    cart = CartPage(auth_page)

    expect(cart.cart_items).to_have_count(1)
    expect(cart.item_names).to_have_text(product_name)


def test_remove_item_from_cart(auth_page: Page):
    inventory = InventoryPage(auth_page)
    product_name = inventory.all_item_names.first.inner_text()
    inventory.add_product_to_cart(product_name)
    auth_page.locator(".shopping_cart_link").click()
    cart = CartPage(auth_page)

    cart.remove_product(product_name)

    expect(cart.cart_items).to_have_count(0)


def test_proceed_to_checkout(auth_page: Page):
    inventory = InventoryPage(auth_page)
    product_name = inventory.all_item_names.first.inner_text()
    inventory.add_product_to_cart(product_name)
    auth_page.locator(".shopping_cart_link").click()
    cart = CartPage(auth_page)

    cart.checkout()

    expect(auth_page).to_have_url(re.compile(r"checkout-step-one\.html"))


def test_continue_shopping_returns_to_inventory(auth_page: Page):
    inventory = InventoryPage(auth_page)
    auth_page.locator(".shopping_cart_link").click()
    cart = CartPage(auth_page)

    cart.continue_shopping()

    expect(auth_page).to_have_url(re.compile(r"inventory\.html"))