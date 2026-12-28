from playwright.sync_api import Page


class OverviewPage:
    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator(".title")
        self.items = page.locator(".cart_item")
        self.finish = page.locator("#finish")

    def item_count(self) -> int:
        return self.items.count()

    def finish(self):
        self.finish.click()
        return self
