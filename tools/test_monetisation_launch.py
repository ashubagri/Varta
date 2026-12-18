import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class MonetisationLaunchTests(unittest.TestCase):
    def test_partner_page_lists_real_scoped_offers_and_no_fake_checkout(self):
        page = (ROOT / "partner.html").read_text(encoding="utf-8")
        self.assertIn('id="issuer-research"', page)
        self.assertIn("₹7,500", page)
        self.assertIn("Issuer History Dossier", page)
        self.assertIn("Corporate-action Reconstruction", page)
        self.assertIn("sample-issuer-history-report.html", page)
        self.assertIn("does not collect payment", page)
        self.assertIn("LinkedIn", page)

    def test_sample_report_has_sources_and_clear_limits(self):
        page = (ROOT / "sample-issuer-history-report.html").read_text(encoding="utf-8")
        self.assertIn("L01711KA1992PLC013218", page)
        self.assertIn("Not established by a primary exchange record", page)
        self.assertIn("not an assurance of recovery", page)
        self.assertIn("Request a scoped research pilot", page)

    def test_homepage_and_forgotten_shareholders_have_professional_research_path(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        forgotten = (ROOT / "forgotten-shareholders.html").read_text(encoding="utf-8")
        self.assertIn('href="partner.html">Work with VARTA', home)
        self.assertIn("Commission research", home)
        self.assertIn("partner.html#issuer-research", forgotten)
        self.assertIn("Basic investor education", forgotten)

    def test_commercial_disclosure_and_privacy_are_linked(self):
        disclosure = (ROOT / "commercial-disclosure.html").read_text(encoding="utf-8")
        privacy = (ROOT / "privacy.html").read_text(encoding="utf-8")
        self.assertIn("Advertising and affiliate links", disclosure)
        self.assertIn("does not sell member personal data", disclosure)
        self.assertIn("Optional analytics and consent", privacy)
        self.assertIn("data-varta-consent-settings", privacy)
        self.assertIn("commercial-disclosure.html", privacy)

    def test_optional_analytics_are_denied_until_visitor_accepts(self):
        script = (ROOT / "analytics.js").read_text(encoding="utf-8")
        self.assertIn("analytics_storage: 'denied'", script)
        self.assertIn("ad_storage: 'denied'", script)
        self.assertIn("Accept optional analytics", script)
        self.assertIn("Reject optional analytics", script)
        self.assertIn("if (granted)", script)
        self.assertIn("loadGoogleTagManager();", script)
        self.assertIn("GTM-MMGQZ39M", script)
        self.assertIn("https://www.googletagmanager.com/gtm.js", script)
        self.assertNotIn("loadGoogleAnalytics();", script)
        self.assertIn("sendFirstPartyCounter();", script)

    def test_sitemap_includes_new_public_commercial_pages(self):
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("sample-issuer-history-report.html", sitemap)
        self.assertIn("commercial-disclosure.html", sitemap)
        self.assertIn("partner.html", sitemap)


if __name__ == "__main__":
    unittest.main()
