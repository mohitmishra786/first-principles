"""Optional web link check, separate from the offline suite. Run on reviewed text only."""
import argparse
import http.client
import ipaddress
import re
import socket
import ssl
import sys
import time
from urllib.parse import urljoin, urlsplit

from check import REPO, ROOT

TIMEOUT = 10
PAUSE = 0.5
HOPS = 5
FAILURES = {"missing", "refused"}


def collect(root):
    """Map each public URL, without its fragment, to the pages that cite it."""
    found = {}
    pages = [*root.glob("*.md"), *(p for base in ("evals", "skills", ".github")
                                   for p in (root / base).rglob("*") if p.suffix in {".md", ".yml"})]
    for page in pages:
        text = page.read_text()
        links = re.findall(r"\]\((https?://[^)\s]*)\)", text)
        links += re.findall(r"^ {0,3}\[[^]]+\]:[ \t]*(https?://\S+)", text, re.M)
        for link in links:
            url = link.partition("#")[0]
            # This repository is private. The offline suite resolves its file links.
            if url != REPO and not url.startswith((REPO + "/", REPO + ".git")):
                found.setdefault(url, set()).add(page.relative_to(root).as_posix())
    return found


def public_address(url):
    """Return one public address or None. Every resolved address must be public."""
    parts = urlsplit(url)
    if parts.scheme != "https" or parts.username or parts.password or parts.port not in (None, 443):
        return None
    if not parts.hostname:
        return None
    found = {item[4][0] for item in socket.getaddrinfo(parts.hostname, 443, type=socket.SOCK_STREAM)}
    if not found or not all(ipaddress.ip_address(a).is_global for a in found):
        return None
    return min(found, key=lambda a: (":" in a, a))


class Pinned(http.client.HTTPSConnection):
    """Connect to the address already checked so a second lookup cannot change it."""

    def __init__(self, host, address):
        super().__init__(host, timeout=TIMEOUT)
        self.address, self.context = address, ssl.create_default_context()

    def connect(self):
        raw = socket.create_connection((self.address, 443), self.timeout)
        self.sock = self.context.wrap_socket(raw, server_hostname=self.host)


def fetch(url, address):
    """Return the status and redirect target. The body is never read."""
    parts = urlsplit(url)
    connection = Pinned(parts.hostname, address)
    try:
        path = (parts.path or "/") + (f"?{parts.query}" if parts.query else "")
        connection.request("GET", path, headers={"User-Agent": "link-check/1.0", "Accept": "*/*"})
        response = connection.getresponse()
        return response.status, response.getheader("Location")
    finally:
        connection.close()


def classify(url, resolve=public_address, get=fetch):
    """Return a state and detail. Only a missing page or a refused URL is a failure."""
    current, permanent = url, False
    for _ in range(HOPS):
        try:
            address = resolve(current)
            if not address:
                return "refused", f"not a public HTTPS address: {current}"
            status, location = get(current, address)
        except (OSError, http.client.HTTPException, ValueError) as exc:
            return "outage", type(exc).__name__
        if status in (301, 302, 303, 307, 308) and location:
            permanent |= status in (301, 308)
            current = urljoin(current, location).partition("#")[0]
            parts = urlsplit(current)
            if re.search(r"(^|[./])(consent|login|signin|accounts)([./]|$)",
                         f"{parts.hostname}{parts.path}"):
                return "consent", f"redirected to {parts.hostname}"
            continue
        if status in (404, 410):
            return "missing", f"HTTP {status}"
        if status == 429:
            return "limited", "HTTP 429"
        if status >= 500:
            return "outage", f"HTTP {status}"
        if not 200 <= status < 300:
            return "blocked", f"HTTP {status}"
        if current != url:
            return "moved" if permanent else "redirect", f"now {current}"
        return "ok", ""
    return "outage", f"more than {HOPS} redirects"


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    totals = {}
    for url, pages in sorted(collect(ROOT).items()):
        state, detail = classify(url)
        totals[state] = totals.get(state, 0) + 1
        if state != "ok":
            print(f"{state:8} {url} {detail} (in {', '.join(sorted(pages))})", flush=True)
        time.sleep(PAUSE)
    print(" | ".join(f"{n} {s}" for s, n in sorted(totals.items())))
    print("A reachable page is not a verified citation. Retry limited, blocked and outage later.")
    return int(any(totals.get(s) for s in FAILURES))


if __name__ == "__main__":
    sys.exit(main())
