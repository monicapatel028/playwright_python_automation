from config.config import BASE_URL


def test_login_page(page):
    page.goto(BASE_URL)
    page.wait_for_timeout(3000)

    assert page.title() == "Swag Labs"

