import pytest
from playwright.sync_api import expect

from pages import CheckoutPage, InventoryPage, LoginPage

VALID_USER = "standard_user"
VALID_PASSWORD = "secret_sauce"


@pytest.fixture
def login_page(page):
    """Открытая страница логина."""
    lp = LoginPage(page)
    lp.open()
    return lp


@pytest.fixture
def inventory_page(page, login_page):
    """Пользователь уже вошёл и видит каталог."""
    login_page.login(VALID_USER, VALID_PASSWORD)
    inventory = InventoryPage(page)
    expect(inventory.title).to_have_text("Products")
    return inventory


@pytest.fixture
def checkout_page(page):
    return CheckoutPage(page)
