"""
Broken Link Checker
-------------------
A simple, beginner-friendly Python script that crawls a target URL, 
finds all hyperlinks (`<a href="...">`), and checks their status codes 
to report broken links (404, 500, etc.) or connection errors.

Dependencies:
- Uses only Python standard library (urllib, html.parser).
"""

from html.parser import HTMLParser
import urllib.parse
import urllib.request
from urllib.error import URLError, HTTPError


class LinkParser(HTMLParser):
    """Custom HTML parser to extract all 'href' attributes from anchor tags."""

    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        # Look for HTML anchor tags
        if tag == "anchor" or tag == "a":
            for attr, value in attrs:
                if attr == "href":
                    self.links.append(value)


def get_html(url):
    """Fetches HTML content from a URL, respecting basic headers."""
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"},
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            # Only parse if content is HTML
            content_type = response.headers.get("Content-Type", "")
            if "text/html" not in content_type:
                return None
            return response.read().decode("utf-8", errors="ignore")
    except Exception as e:
        print(f"[-] Error fetching base URL {url}: {e}")
        return None


def check_link(url):
    """Checks a single URL and returns its status or error message."""
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"},
    )
    try:
        # Use a HEAD request first if possible, but GET is safer for compatibility
        with urllib.request.urlopen(req, timeout=5) as response:
            return response.status, "OK"
    except HTTPError as e:
        return e.code, f"HTTP Error: {e.reason}"
    except URLError as e:
        return None, f"URL Error: {e.reason}"
    except Exception as e:
        return None, f"Error: {e}"


def check_website_links(start_url):
    """Main function to crawl the page and check all discovered links."""
    print(f"[*] Fetching page: {start_url}")
    html_content = get_html(start_url)

    if not html_content:
        print("[-] Could not retrieve page content. Exiting.")
        return

    # Parse links
    parser = LinkParser()
    parser.feed(html_content)

    # Normalize and deduplicate links
    raw_links = parser.links
    unique_links = set()

    for link in raw_links:
        # Resolve relative URLs to absolute URLs
        absolute_url = urllib.parse.urljoin(start_url, link)
        parsed_url = urllib.parse.urlparse(absolute_url)

        # Only check http and https links
        if parsed_url.scheme in ["http", "https"]:
            # Remove anchor fragments (e.g., page.html#section -> page.html)
            clean_url = absolute_url.split("#")[0]
            unique_links.add(clean_url)

    print(
        f"[*] Found {len(unique_links)} unique internal/external links. Checking..."
    )
    print("-" * 60)

    broken_count = 0
    working_count = 0

    for link in sorted(unique_links):
        status, message = check_link(link)

        # Consider 200-399 as success (including redirects)
        if status and 200 <= status < 400:
            print(f"[WORKING] ({status}) {link}")
            working_count += 1
        else:
            print(f"[BROKEN ] ({message}) {link}")
            broken_count += 1

    print("-" * 60)
    print(f"[*] Scan complete.")
    print(f"    Working links: {working_count}")
    print(f"    Broken links:  {broken_count}")


if __name__ == "__main__":
    # Example usage:
    # You can change this to any public website you want to test.
    target_website = "http://example.com"
    check_website_links(target_website)
