import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

class Crawler:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")
        self.visited = set()
        self.links = []

    def crawl(self, url=None):
        url = url or self.base_url

        # avoid duplicate visits
        if url in self.visited:
            return

        self.visited.add(url)

        try:
            r = requests.get(url, timeout=5)
            soup = BeautifulSoup(r.text, "html.parser")

            for a in soup.find_all("a", href=True):
                href = a["href"]
                full_url = urljoin(self.base_url, href)

                # Only crawl internal links
                if self.base_url in full_url and full_url not in self.visited:
                    self.links.append(full_url)
                    self.crawl(full_url)

        except Exception:
            pass



def run_crawler():
    base = "http://localhost:3000"
    c = Crawler(base)
    c.crawl()
    return c.links
