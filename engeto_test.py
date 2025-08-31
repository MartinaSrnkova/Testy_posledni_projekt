import pytest
from playwright.sync_api import Page, sync_playwright

# Fixture pro page
@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)  # viditelný a pomalejší
        context = browser.new_context()
        page = context.new_page()
        yield page
        browser.close()

# 1. Test: Ověření načtení homepage
def test_homepage_loads(page: Page):
    page.goto("https://engeto.cz/")
    page.wait_for_load_state("load", timeout=20000)
    assert "ENGETO" in page.title().upper()

# 2. Test: Otevřeme stránku příběhů
def test_open_all_stories(page: Page):
    page.goto("https://engeto.cz/")
    page.wait_for_load_state("load", timeout=15000)

    # Scrollování
    for _ in range(8):  
        page.evaluate("window.scrollBy(0, 500)")
        page.wait_for_timeout(500)  

    # Kratší pauza před kliknutím
    page.wait_for_timeout(1000)

    # Klikneme na tlačítko
    stories_button = page.locator("a:has-text('Všechny příběhy')").first
    page.wait_for_timeout(1000)
    stories_button.click()
    page.wait_for_load_state("load", timeout=15000)

    # Ověříme, že se na stránce nachází slovo 'absolventů' v nadpisu
    header = page.locator("h1").text_content()
    assert "absolventů" in header.lower()

# 3. Test: Otevření konkrétního Python kurzu
def test_open_python_course(page: Page):
    page.goto("https://engeto.cz/kurzy/python")
    course_link = page.locator("a:has-text('Python kurz')").first
    course_link.click()
    page.wait_for_load_state("load", timeout=20000)
     # pomalé scrollování dolů
    for i in range(5): 
        page.evaluate("window.scrollBy(0, 100)")
        page.wait_for_timeout(500)
    assert "python" in page.url.lower()
