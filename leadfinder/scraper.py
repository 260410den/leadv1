import requests
import re
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def scrape_website(url):

    try:

        response = requests.get(
            url,
            headers=HEADERS,
            timeout=10
        )

        soup = BeautifulSoup(response.text, "html.parser")

        text = soup.get_text(" ", strip=True)

        nama = soup.title.text.strip() if soup.title else "-"

        emails = re.findall(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            text
        )

        phones = re.findall(
            r"(?:\+62|62|0)[0-9\s\-()]{8,}",
            text
        )

        return {
            "nama": nama,
            "email": list(set(emails)),
            "telepon": list(set(phones)),
            "alamat": "-",
            "website": url
        }

    except Exception as e:

        return {
            "error": str(e)
        }