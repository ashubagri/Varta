"""Browser checks that the retired Individual Wealth Finder no longer exposes public research."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

ROOT = Path(__file__).resolve().parents[1]
PAGE = "individual-wealth-finder.html"

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass

def main():
    from playwright.sync_api import sync_playwright
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(ROOT)))
    Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 390, "height": 844})
            requests = []
            page.on("request", lambda req: requests.append(req.url))
            for width, height in [(360, 800), (390, 844), (768, 1024), (1280, 900), (1366, 900)]:
                page.set_viewport_size({"width": width, "height": height})
                response = page.goto(f"{base}/{PAGE}", wait_until="domcontentloaded")
                assert response and response.status == 200, f"Retired Finder page failed at {width}px"
                assert "noindex" in page.locator('meta[name="robots"]').get_attribute("content").lower()
                assert page.locator('link[rel="canonical"]').get_attribute("href") == "https://ashubagri.github.io/Varta/partner.html"
                assert "This research is not offered as a public self-service tool." in page.locator("h1").inner_text()
                assert page.get_by_role("link", name="Discuss private research").count() == 1
                assert page.locator("input, textarea, select, button").count() == 0
                assert "data/forgotten-shareholders/" not in page.content()
                size = page.evaluate("({w:document.documentElement.clientWidth,s:document.documentElement.scrollWidth})")
                assert size["s"] <= size["w"] + 2, f"Horizontal overflow at {width}px: {size}"
            assert not any("data/forgotten-shareholders/" in url for url in requests), "Retired Finder requested public research CSVs"
            browser.close()
    finally:
        server.shutdown()

if __name__ == "__main__":
    main()
