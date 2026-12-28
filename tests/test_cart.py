def test_cart_shows_added_item(cart_page, inventory_page):
    inventory_page.open()
    inventory_page.add_first_to_cart()
    inventory_page.open_cart()
    assert cart_page.title.inner_text() == "Your Cart"
    assert cart_page.item_count() == 1


def test_cart_checkout_starts_checkout(cart_page, inventory_page):
    inventory_page.open()
    inventory_page.add_first_to_cart()
    inventory_page.open_cart()
    cart_page.checkout()
    assert cart_page.page.locator("#first-name").is_visible()
