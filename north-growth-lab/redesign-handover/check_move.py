"""Check one agreed website-move journey using public GET requests."""
import argparse
import json
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urljoin


def words(text):
    return " ".join(text.split())


class Page(HTMLParser):
    def __init__(self, url):
        super().__init__()
        self.url = url
        self.base_href = None
        self.canonicals = []
        self.links = []
        self.href = None
        self.anchor_text = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "base" and self.base_href is None and attrs.get("href"):
            self.base_href = attrs["href"]
        elif tag == "link" and "canonical" in (attrs.get("rel") or "").lower().split():
            self.canonicals.append(attrs.get("href"))
        elif tag == "a":
            self.href = attrs.get("href")
            self.anchor_text = []
        elif tag == "img" and self.href and attrs.get("alt"):
            self.anchor_text.append(attrs["alt"])

    def handle_data(self, data):
        if self.href:
            self.anchor_text.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self.href is not None:
            self.links.append((self.href, words("".join(self.anchor_text))))
            self.href = None

    def absolute(self, href):
        return urljoin(urljoin(self.url, self.base_href or ""), href)


def get(url, body):
    result = subprocess.run(
        ["curl", "--disable", "--globoff", "--silent", "--show-error", "--max-time", "20", "--proto", "=http,https",
         "--output", str(body), "--write-out", "%{http_code} %{redirect_url}", "--url", url],
        capture_output=True, text=True, check=False,
    )
    if result.returncode:
        raise ValueError(f"Could not read {url}: {result.stderr.strip()}")
    status, _, redirect = result.stdout.partition(" ")
    return int(status), redirect


def check(journey, body):
    old, pages = journey["old_url"], journey["pages"]
    if not pages:
        raise ValueError("Supply at least the expected landing page.")
    status, redirect = get(old, body)
    if status not in (301, 308) or redirect != pages[0]["url"]:
        raise ValueError(f"Expected a direct permanent move to {pages[0]['url']}. "
                         f"Observed {status} {redirect or '(no redirect)'} at {old}")
    print(f"{status} {old} -> {redirect}")
    for index, expected in enumerate(pages):
        url = expected["url"]
        status, _ = get(url, body)
        if status != 200:
            raise ValueError(f"Expected 200 at {url}. Observed {status}")
        page = Page(url)
        page.feed(body.read_text(encoding="utf-8"))
        page.close()
        canonicals = [page.absolute(href) if href else None for href in page.canonicals]
        if canonicals != [url]:
            raise ValueError(f"Expected one self-canonical at {url}. Observed {canonicals}")
        print(f"200 {url} (self-canonical)")
        if index + 1 < len(pages):
            target = pages[index + 1]["url"]
            label = words(expected["next_link_text"])
            if not any(page.absolute(href) == target and text == label for href, text in page.links):
                raise ValueError(f"Missing link {label!r} to {target} in the HTML at {url}")
            print(f"    Link: {label} -> {target}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("journey", nargs="?", type=Path,
                        default=Path(__file__).with_name("journey.json"))
    args = parser.parse_args()
    try:
        journey = json.loads(args.journey.read_text(encoding="utf-8"))
        with TemporaryDirectory() as directory:
            check(journey, Path(directory) / "response")
    except (ValueError, OSError, KeyError, TypeError) as error:
        print(f"Check stopped: {error}", file=sys.stderr)
        return 1
    print("HTTP and HTML checks passed. Complete the buyer walkthrough on a phone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
