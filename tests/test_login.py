import pytest


def test_valid_login_standard_user(login_page):
    login_page.open().login("standard_user", "secret_sauce")
    assert login_page.page.locator(".title").inner_text() == "Products"


def test_invalid_login_shows_error(login_page):
    login_page.open().login("standard_user", "wrong_password")
    assert "Username and password do not match" in login_page.error_message()


def test_locked_out_user_shows_error(login_page):
    login_page.open().login("locked_out_user", "secret_sauce")
    assert "Sorry, this user has been locked out" in login_page.error_message()


def test_empty_username_shows_error(login_page):
    login_page.open().login("", "secret_sauce")
    assert "Username is required" in login_page.error_message()


def test_empty_password_shows_error(login_page):
    login_page.open().login("standard_user", "")
    assert "Password is required" in login_page.error_message()


def test_wrong_username_shows_error(login_page):
    login_page.open().login("wrong_user", "secret_sauce")
    assert "Username and password do not match" in login_page.error_message()
