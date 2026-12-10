#!/usr/bin/env python3
"""Structural mobile-readiness checks for key VARTA Forgotten Shareholders pages."""
from pathlib import Path
from html.parser import HTMLParser
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PAGES = [
    "forgotten-shareholders.html",
    "forgotten-shareholders-platform.html",
    "certificate-decoder.html",
    "company-history-tracker.html",
    "iepf-filing-index.html",
    "unclaimed-assets.html",
    "forgotten-shareholders/hi-tech-winding-systems.html",
    "forgotten-shareholders/interactive-financial-services.html",
    "forgotten-shareholders/kesar-greenfield-international.html",
    "forgotten-shareholders/kome-on-communication.html",
    "forgotten-shareholders/lakshya-securities-credit-holdings.html",
    "forgotten-shareholders/lympha-laboratories.html",
    "forgotten-shareholders/maa-leafin-capital.html",
    "forgotten-shareholders/moon-holdings-big-star-films.html",
    "forgotten-shareholders/naisargik-agritech-india.html",
]

class ViewportParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.viewport = False
    def handle_starttag(self, tag, attrs):
        if tag.lower() == "meta":
            a = dict(attrs)
            if (a.get("name", "").lower() == "viewport"
                and "width=device-width" in a.get("content", "").lower()):
                self.viewport = True

errors = []
for relative in PAGES:
    path = ROOT / relative
    if not path.exists():
        errors.append(f"{relative}: missing page")
        continue
    text = path.read_text(encoding="utf-8")
    parser = ViewportParser()
    parser.feed(text)
    if not parser.viewport:
        errors.append(f"{relative}: missing responsive viewport meta")
    # Structural check: responsive layout should constrain content or provide
    # a narrow-screen rule/scroll container for wide tables.
    responsive = bool(re.search(r"max-width\s*:\s*[^;]+|@media\s*\(", text, re.I)
                      or re.search(r"overflow-x\s*:\s*auto", text, re.I))
    if not responsive:
        errors.append(f"{relative}: no responsive width/media/overflow rule found")
    if re.search(r"(?<![-\w])width\s*:\s*\d{3,}px", text, re.I):
        errors.append(f"{relative}: fixed wide pixel width may overflow on mobile")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"Mobile structural checks passed for {len(PAGES)} VARTA pages.")
