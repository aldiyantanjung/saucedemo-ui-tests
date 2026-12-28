def test_checkout_with_valid_info(checkout_page, cart_page, inventory_page):
    inventory_page.open()
    inventory_page.add_first_to_cart()
    inventory_page.open_cart()
    cart_page.checkout()
    checkout_page.fill_and_continue("Aldiyan", "Tanjung", "12345")
    assert checkout_page.page.locator(".title").inner_text() == "Checkout: Overview"
    checkout_page.finish()
    assert checkout_page.page.locator(".title").inner_text() == "Checkout: Complete!"


def test_checkout_missing_first_name(checkout_page, cart_page, inventory_page):
    inventory_page.open()
    inventory_page.add_first_to_cart()
    inventory_page.open_cart()
    cart_page.checkout()
    checkout_page.first_name.fill("")
    checkout_page.last_name.fill("Tanjung")
    checkout_page.postal_code.fill("12345")
    checkout_page.continue_button.click()
    assert "First Name is required" in checkout_page.error_message()


def test_checkout_missing_last_name(checkout_page, cart_page, inventory_page):
    inventory_page.open()
    inventory_page.add_first_to_cart()
    inventory_page.open_cart()
    cart_page.checkout()
    checkout_page.first_name.fill("Aldiyan")
    checkout_page.last_name.fill("")
    checkout_page.postal_code.fill("12345")
    checkout_page.continue_button.click()
    assert "Last Name is required" in checkout_page.error_message()


def test_checkout_missing_postal_code(checkout_page, cart_page, inventory_page):
    inventory_page.open()
    inventory_page.add_first_to_cart()
    inventory_page.open_cart()
    cart_page.checkout()
    checkout_page.first_name.fill("Aldiyan")
    checkout_page.last_name.fill("Tanjung")
    checkout_page.postal_code.fill("")
    checkout_page.continue_button.click()
    assert "Postal Code is required" in checkout_page.error_message()
