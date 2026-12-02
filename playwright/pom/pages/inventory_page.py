from playwright.sync_api import Page 

class InventoryPage:
    def __init__(self ,  page:Page):
        self.page = page
        self.all_item_prices = self.page.locator(".inventory_item_price")
        self._product_carts = self.page.locator(".inventory_item")
        self.cart_badge = self.page.locator(".shopping_cart_badge")
        self.sort_product = self.page.locator(".product_sort_container")
           
    def _get_product_cart(self,product_name):
        return self._product_carts.filter(has_text=product_name)
    
    def add_product_to_cart(self,product_name):
        card = self._get_product_cart(product_name)
        card.get_by_role("button" , name="Add to cart").click()
    
    def remove_product_to_cart(self,product_name):
        card = self._get_product_cart(product_name)
        card.get_by_role("button" , name="Remove").click()
        
    def sort_products(self , sort_option):
        self.sort_product.select_option(value=sort_option)
                                                                      