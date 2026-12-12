from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.cricbuzz.com/", wait_until="domcontentloaded")

    # Wait for the match score cards to appear
    # Cricbuzz uses specific class names like text-cbTxtSec and text-cbTxtPrim
    page.wait_for_selector("div.flex.flex-col.gap-3", timeout=15000)

    # Locate all visible match cards
    cards = page.locator("div.flex.flex-col.gap-3:visible")
    count = cards.count()

    print(f"Found {count} match cards:\n" + "=" * 30)

    for i in range(count):
        card = cards.nth(i)
        
        # Each card contains rows with team and score
        rows = card.locator("div.flex.items-center.justify-between:visible, div.flex.items-center.gap-4:visible")
        row_count = rows.count()
        
        if row_count == 0:
            continue
            
        print(f"--- Match {i + 1} ---")
        for j in range(row_count):
            row = rows.nth(j)
            
            # Extract team name (either desktop or mobile text)
            team_elem = row.locator("span[class*='text-cbTxt']:visible").first
            team = team_elem.inner_text().strip() if team_elem.count() > 0 else "Team"
            
            # Extract score
            score_elem = row.locator("span[class*='font-medium']:visible, span[class*='font-semibold']:visible").first
            score = score_elem.inner_text().strip() if score_elem.count() > 0 else "Yet to bat"
            
            print(f"{team:<15} : {score}")
        print()

    page.screenshot(path="score.png")
    browser.close()
