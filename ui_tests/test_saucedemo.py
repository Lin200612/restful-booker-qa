import re

import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui


def test_login_with_valid_user(page, login_page):
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url(re.compile(r".*/inventory\.html"))


@pytest.mark.negative
def test_login_with_wrong_password(login_page):
    login_page.login("standard_user", "wrong_password")
    expect(login_page.error).to_contain_text(
        "Username and password do not match"
    )


@pytest.mark.negative
def test_login_locked_out_user(login_page):
    login_page.login("locked_out_user", "secret_sauce")
    expect(login_page.error).to_contain_text("locked out")


@pytest.mark.negative
def test_login_with_empty_fields(login_page):
    login_page.login_button.click()
    expect(login_page.error).to_contain_text("Username is required")


def test_inventory_shows_six_products(inventory_page):
    expect(inventory_page.items).to_have_count(6)


def test_add_product_updates_cart_badge(inventory_page):
    inventory_page.add_to_cart("sauce-labs-backpack")
    expect(inventory_page.cart_badge).to_have_text("1")


def test_full_checkout(page, inventory_page, checkout_page):
    inventory_page.add_to_cart("sauce-labs-backpack")
    inventory_page.cart_link.click()
    checkout_page.checkout_button.click()
    checkout_page.fill_info("Ivan", "Tester", "432000")
    checkout_page.finish_button.click()
    expect(checkout_page.complete_header).to_have_text(
        "Thank you for your order!"
    )


def test_logout(page, inventory_page, login_page):
    inventory_page.logout()
    expect(login_page.login_button).to_be_visible()
