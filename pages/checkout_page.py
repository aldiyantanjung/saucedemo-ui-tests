from playwright.sync_api import Page


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.postal_code = page.locator("#postal-code")
        self.continue_button = page.locator("#continue")
        self.cancel = page.locator("button:has-text('Cancel')")
        self.finish_button = page.locator("#finish")
        self.error = page.locator("[data-test='error']")

    def fill_and_continue(self, first: str, last: str, postal: str):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postal)
        self.continue_button.click()
        self.page.wait_for_url("**/checkout-step-two.html**")
        self.page.wait_for_load_state("networkidle")
        self.finish_button.wait_for(state="visible")
        return self

    def cancel(self):
        self.cancel.click()
        return self

    def finish(self):
        self.finish_button.click()
        self.page.wait_for_url("**/checkout-complete.html**")
        self.page.wait_for_function("() => document.querySelector('.title')?.textContent === 'Checkout: Complete!'")
        return self

    def error_message(self) -> str:
        return self.error.inner_text()
