from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.cricbuzz.com/")
    # page.wait_for_selector(...)      # the selector you found
    # score = page.inner_text(...)
    match = page.locator(
        "div[class='shadow rounded-md overflow-hidden']"
    ).first
    
    match.wait_for(timeout=30000)
    score = match.inner_text()
    print(score)
    page.screenshot(path="score.png")
    browser.close()