def test_inventory_loads_with_six_items(inventory_page):
    inventory_page.open()
    assert inventory_page.title.inner_text() == "Products"
    assert inventory_page.item_count() == 6


def test_sort_by_name_ascending(inventory_page):
    inventory_page.open()
    inventory_page.sort_by("az")
    names = [inventory_page.page.locator(".inventory_item_name").nth(i).inner_text() for i in range(6)]
    assert names == sorted(names)


def test_sort_by_price_low_to_high(inventory_page):
    inventory_page.open()
    inventory_page.sort_by("price_low")
    prices = [float(inventory_page.page.locator(".inventory_item_price").nth(i).inner_text().replace("$", "")) for i in range(6)]
    assert prices == sorted(prices)


def test_add_to_cart_shows_badge(inventory_page):
    inventory_page.open()
    inventory_page.add_first_to_cart()
    assert inventory_page.cart_badge_count() == "1"


def test_remove_from_cart_hides_badge(inventory_page):
    inventory_page.open()
    inventory_page.add_first_to_cart()
    inventory_page.remove_first_from_cart()
    assert not inventory_page.cart_badge.is_visible()


def test_open_product_detail(inventory_page):
    inventory_page.open()
    inventory_page.open_first_product()
    assert "inventory-item.html" in inventory_page.page.url
