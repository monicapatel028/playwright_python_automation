from config.config import BASE_URL
from utils.logger import logger


def test_valid_login(page):

    logger.info("Opening Sauce Demo")

    page.goto(BASE_URL)

    logger.info("Entering username")
    page.locator("#user-name").fill("standard_user")

    logger.info("Entering password")
    page.locator("#password").fill("secret_sauce")

    logger.info("Clicking Login")
    page.locator("#login-button").click()

    logger.info("Verifying inventory page")

    assert page.locator(".inventory_list").is_visible()

    logger.info("Login successful")

    