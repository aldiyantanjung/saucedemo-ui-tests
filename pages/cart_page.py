from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator(".title")
        self.items = page.locator(".cart_item")
        self.checkout_button = page.locator("button:has-text('Checkout')")
        self.continue_shopping_button = page.locator("button:has-text('Continue Shopping')")

    def item_count(self) -> int:
        return self.items.count()

    def checkout(self):
        self.checkout_button.click()
        self.page.wait_for_selector("#first-name", state="visible")
        return self

    def continue_shopping(self):
        self.continue_shopping_button.click()
        self.page.wait_for_url("**/inventory.html**")
        self.page.wait_for_load_state("networkidle")
        return self
