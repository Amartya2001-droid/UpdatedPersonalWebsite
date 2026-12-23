from html.parser import HTMLParser
from pathlib import Path
import unittest


class Tags(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags = []
        self.feed(Path(path).read_text())

    def handle_starttag(self, tag, attributes):
        self.tags.append((tag, dict(attributes)))


class SecurityChecks(unittest.TestCase):
    def test_contact_constraints(self):
        tags = Tags("send message/sendMssg.html").tags
        fields = {a["name"]: a for t, a in tags
                  if t in ("input", "textarea") and "name" in a}
        self.assertEqual(fields["email"]["type"], "email")
        self.assertEqual(fields["number"]["type"], "tel")
        self.assertEqual(fields["message"]["maxlength"], "2000")
        self.assertIn("required", fields["message"])
        self.assertTrue(any(t == "div" and a.get("data-captcha") == "true"
                            for t, a in tags))
        self.assertTrue(any(t == "script" and a.get("src") ==
                            "https://web3forms.com/client/script.js" for t, a in tags))
        self.assertTrue(any(t == "form" and a.get("action") ==
                            "https://api.web3forms.com/submit" and a.get("method") == "POST"
                            for t, a in tags))

    def test_browser_guards(self):
        self.assertTrue(all("noopener" in a.get("rel", "")
                            for t, a in Tags("index.html").tags if a.get("target") == "_blank"))
        headers = Path("_headers").read_text()
        self.assertIn("object-src 'none'", headers)
        self.assertIn("frame-ancestors 'none'", headers)
        self.assertIn("form-action 'self' https://api.web3forms.com", headers)
        self.assertIn("Content-Security-Policy-Report-Only:", headers)
        self.assertIn("open-simplex-noise@2.5.0", Path("index.js").read_text())


if __name__ == "__main__":
    unittest.main()
