from playwright.sync_api import Page


class ProductPage:
    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator(".title")
        self.description = page.locator(".inventory_item_desc")
        self.price = page.locator(".inventory_item_price")
        self.add_to_cart = page.locator("button:has-text('Add to cart')")
        self.back = page.locator("button:has-text('Back to products')")

    def add_to_cart(self):
        self.add_to_cart.click()
        return self

    def back_to_products(self):
        self.back.click()
        return self
