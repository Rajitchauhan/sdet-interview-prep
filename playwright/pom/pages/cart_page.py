from playwright.sync_api import expect , Page

class CartPage:
    def __init__(self , page:Page):
        self.page = page
        self._cart_item = self.page.locator(".cart_item")
    
    def _get_cart_item(self, product_name):
        return self._cart_item.filter(has_text=product_name)

    def remove_product(self , product_name):
        btn = self._get_cart_item(product_name)
        btn.get_by_role("button" , name="Remove").click()

    def checkout(self):
        pass  

    def continue_shopping(self):
        pass 
    
