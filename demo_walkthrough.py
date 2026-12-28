"""Record a SauceDemo UI walkthrough with a yellow helper indicator.

For every action the order is: yellow marker -> marker disappears -> fill/click.
The caption sits at the bottom; targets are scrolled clear of it.
"""
from pathlib import Path
import subprocess

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
VIDEO_DIR = ROOT / "videos"
VIDEO_DIR.mkdir(exist_ok=True)
OUT = ROOT / "saucedemo-demo.mp4"

CAPTION_JS = """
text => {
  let el = document.getElementById('demo-caption');
  if (!el) {
    el = document.createElement('div');
    el.id = 'demo-caption';
    el.style.cssText = 'position:fixed;left:50%;bottom:3vh;transform:translateX(-50%);z-index:2147483647;pointer-events:none;background:rgba(0,0,0,.86);color:#fff;font:600 clamp(18px,2.1vw,34px)/1.35 Arial,Helvetica,sans-serif;padding:.55em 1em;border-radius:6px;max-width:86%;text-align:center;white-space:normal;';
    document.body.appendChild(el);
  }
  el.textContent = text;
}
"""

MARK_CSS = """
.demo-target { outline: 4px solid #ffd400 !important; outline-offset: 3px !important; background: #fff9c4 !important; }
"""

SCROLL_JS = """
el => {
  const r = el.getBoundingClientRect();
  const target = innerHeight * 0.34;
  window.scrollBy(0, r.top + r.height / 2 - target);
}
"""


def caption(page, text):
    page.evaluate(CAPTION_JS, text)


def scroll_target(page, locator):
    locator.scroll_into_view_if_needed()
    try:
        locator.evaluate(SCROLL_JS)
    except Exception:
        pass
    page.wait_for_timeout(250)


def mark(page, locator, hold=800):
    locator.evaluate("el => el.classList.add('demo-target')")
    page.wait_for_timeout(hold)
    locator.evaluate("el => el.classList.remove('demo-target')")
    page.wait_for_timeout(150)


def ensure_css(page):
    page.add_style_tag(content=MARK_CSS)


def fill(page, locator, value, text):
    ensure_css(page)
    caption(page, text)
    scroll_target(page, locator)
    mark(page, locator)
    locator.fill(value)
    page.wait_for_timeout(250)


def click(page, locator, text):
    ensure_css(page)
    caption(page, text)
    scroll_target(page, locator)
    mark(page, locator)
    locator.click()
    page.wait_for_timeout(250)


def select(page, locator, value, text):
    ensure_css(page)
    caption(page, text)
    scroll_target(page, locator)
    mark(page, locator)
    locator.select_option(value)
    page.wait_for_timeout(300)


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            viewport={"width": 1280, "height": 720},
            record_video_dir=str(VIDEO_DIR),
            record_video_size={"width": 1280, "height": 720},
        )
        page = context.new_page()
        page.add_style_tag(content=MARK_CSS)
        page.goto("https://www.saucedemo.com/")
        page.wait_for_selector("#user-name")

        fill(page, page.locator("#user-name"), "standard_user", "1. Type username")
        fill(page, page.locator("#password"), "secret_sauce", "2. Type password")
        click(page, page.locator("#login-button"), "3. Click Login")
        page.wait_for_selector(".inventory_item")

        first = page.locator(".inventory_item").first.locator("button:has-text('Add to cart')")
        click(page, first, "4. Add first product to cart")
        click(page, page.locator(".shopping_cart_link"), "5. Open cart")
        page.wait_for_url("**/cart.html")
        click(page, page.locator("button:has-text('Checkout')"), "6. Click Checkout")
        page.wait_for_selector("#first-name")

        fill(page, page.locator("#first-name"), "Aldiyan", "7. Enter first name")
        fill(page, page.locator("#last-name"), "Tanjung", "8. Enter last name")
        fill(page, page.locator("#postal-code"), "12345", "9. Enter postal code")
        click(page, page.locator("#continue"), "10. Click Continue")
        page.wait_for_selector("#finish")
        click(page, page.locator("#finish"), "11. Click Finish")
        page.wait_for_url("**/checkout-complete.html")
        caption(page, "Order completed")
        page.wait_for_timeout(4000)

        context.close()
        browser.close()

    webm = max(VIDEO_DIR.glob("*.webm"), key=lambda path: path.stat().st_mtime)
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(webm), "-movflags", "+faststart", str(OUT)],
        check=True,
    )
    print(OUT)


if __name__ == "__main__":
    main()