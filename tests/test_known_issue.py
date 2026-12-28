import pytest


@pytest.mark.xfail(reason="Known SauceDemo problem_user image bug: product images do not load")
def test_problem_user_product_images_load(page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "problem_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    image = page.locator(".inventory_item_img").first
    loaded = image.evaluate("img => img.complete && img.naturalWidth > 0")
    assert loaded is True
