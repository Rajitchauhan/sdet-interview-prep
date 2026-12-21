from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self._product_carts = self.page.locator(".inventory_item")
        self.sort_product = self.page.locator(".product_sort_container")
        self.cart_badge = self.page.locator(".shopping_cart_badge")
        self.all_item_prices = self.page.locator(".inventory_item_price")
        self.all_item_names = self.page.locator(".inventory_item_name")

    def _get_cart_item(self, product_name: str):
        return self.cart_items.filter(has_text=product_name)

    def remove_product(self, product_name: str):
        item = self._get_cart_item(product_name)
        item.get_by_role("button", name="Remove").click()

    def checkout(self):
        self._checkout_btn.click()

    def continue_shopping(self):
        self._continue_shopping_btn.click()