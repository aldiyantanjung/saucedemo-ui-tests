from playwright.sync_api import Page


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator(".title")
        self.items = page.locator(".inventory_item")
        self.sort = page.locator(".select_container")
        self.cart_link = page.locator(".shopping_cart_link")
        self.cart_badge = page.locator(".shopping_cart_link .shopping_cart_badge")
        self.menu_button = page.locator("#menu_button")
        self.logout = page.locator("#logout_sidebar_link")
        self.first_item = page.locator(".inventory_item").first
        self.first_item_name = self.first_item.locator(".inventory_item_name")
        self.first_item_add = self.first_item.locator("button:has-text('Add to cart')")
        self.first_item_remove = self.first_item.locator("button:has-text('Remove')")

    def open(self):
        self.page.goto("https://www.saucedemo.com/inventory.html")
        return self

    def item_count(self) -> int:
        return self.items.count()

    def first_item_name_text(self) -> str:
        return self.first_item_name.inner_text()

    def add_first_to_cart(self):
        self.first_item_add.click()
        return self

    def remove_first_from_cart(self):
        self.first_item_remove.click()
        return self

    def cart_badge_count(self) -> str:
        return self.cart_badge.inner_text() if self.cart_badge.is_visible() else "0"

    def sort_by(self, value: str):
        values = {"az": "az", "za": "za", "price_low": "lohi", "price_high": "hilo"}
        self.page.locator(".product_sort_container").select_option(values[value])
        return self

    def open_first_product(self):
        self.first_item_name.click()
        self.page.wait_for_url("**/inventory-item.html**")
        return self

    def open_cart(self):
        self.cart_link.click()
        self.page.wait_for_url("**/cart.html**")
        self.page.wait_for_load_state("networkidle")
        return self

    def logout(self):
        self.menu_button.click()
        self.logout.click()
        return self
