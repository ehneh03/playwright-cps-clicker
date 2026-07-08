from playwright.sync_api import sync_playwright
import time


URL = "https://cpstest.org/"
DURATION_SECONDS = 5


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=0
        )

        page = browser.new_page(viewport={"width": 1280, "height": 900})
        page.goto(URL, wait_until="networkidle")

        click_area = page.locator("#start")
        click_area.wait_for(state="visible", timeout=10000)
        click_area.scroll_into_view_if_needed()

        box = click_area.bounding_box()

        if box is None:
            print("Could not find clickable area.")
            browser.close()
            return

        # Get the centre of the clickable box
        x = box["x"] + box["width"] / 2
        y = box["y"] + box["height"] / 2

        start_time = time.time()
        click_count = 0

        while time.time() - start_time < DURATION_SECONDS:
            page.mouse.click(x, y)
            click_count += 1

        print(f"Clicked {click_count} times in {DURATION_SECONDS} seconds.")
        print(f"CPS: {click_count / DURATION_SECONDS:.2f}")

        input("Press Enter to close the browser...")
        browser.close()


if __name__ == "__main__":
    main()
