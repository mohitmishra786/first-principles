"""Offline tests for the optional web link check. No request leaves the process."""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import links

URL = "https://example.org/page"


class WebLinks(unittest.TestCase):
    def state(self, *replies):
        replies = iter(replies)

        def get(url, address):
            reply = next(replies)
            if isinstance(reply, Exception):
                raise reply
            return reply
        return links.classify(URL, resolve=lambda url: "public", get=get)[0]

    def test_states(self):
        for expected, *replies in [
                ("ok", (200, None)), ("missing", (404, None)), ("missing", (410, None)),
                ("limited", (429, None)), ("blocked", (403, None)), ("outage", (503, None)),
                ("outage", TimeoutError()), ("moved", (301, "/new"), (200, None)),
                ("redirect", (302, "/new"), (200, None)), ("missing", (301, "/new"), (404, None)),
                ("consent", (302, "https://consent.example.org/x")),
                ("consent", (302, "/login?next=page")),
                ("outage", *[(302, "/loop")] * links.HOPS)]:
            with self.subTest(expected=expected, replies=replies):
                self.assertEqual(self.state(*replies), expected)

    def test_private_destinations_are_never_requested(self):
        def forbidden(url, address):
            self.fail("requested " + url)

        for address in ("127.0.0.1", "10.0.0.8", "169.254.169.254", "::1", "fd00::1"):
            answer = [(2, 1, 6, "", ("93.184.216.34", 443)), (2, 1, 6, "", (address, 443))]
            with self.subTest(address=address), \
                    mock.patch("links.socket.getaddrinfo", return_value=answer):
                self.assertEqual(links.classify(URL, get=forbidden)[0], "refused")
        with mock.patch("links.socket.getaddrinfo", side_effect=AssertionError("looked up")):
            for url in ("http://example.org", "https://user:pw@example.org", "https://example.org:8443",
                        "file:///etc/hosts"):
                with self.subTest(url=url):
                    self.assertEqual(links.classify(url, get=forbidden)[0], "refused")

    def test_redirect_to_a_private_address_stops(self):
        seen = []

        def get(url, address):
            seen.append(url)
            return 302, "https://internal.example/"
        result = links.classify(URL, get=get,
                                resolve=lambda url: None if "internal" in url else "public")
        self.assertEqual((result[0], seen), ("refused", [URL]))

    def test_collection(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "skills").mkdir()
            (root / "README.md").write_text(
                f"[a]({URL}#one) [b]({URL}#two) [own]({links.REPO}/actions) [local](x.md)\n\n[r]: {URL}2\n")
            (root / "skills/x.md").write_text(f"[a]({URL})")
            self.assertEqual(links.collect(root), {URL: {"README.md", "skills/x.md"}, URL + "2": {"README.md"}})
