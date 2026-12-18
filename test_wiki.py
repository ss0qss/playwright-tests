from playwright.sync_api import sync_playwright, expect


def test_wikipedia_search_and_navigation():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("https://ru.wikipedia.org/wiki/Заглавная_страница")

        expect(page.locator("h1", has_text="Добро пожаловать")).to_be_visible()

        search_input = page.locator("input[name='search']").first
        search_input.fill("Москва")
        search_input.press("Enter")

        expect(page.locator("h1#firstHeading")).to_contain_text("Москва")

        page.get_by_role("link", name="Московский Кремль").first.click()

        expect(page.locator("h1#firstHeading")).to_contain_text("Московский Кремль")

        browser.close()
