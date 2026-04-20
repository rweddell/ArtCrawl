import feedparser
from urllib.parse import quote_plus

_RSS_URL = "https://backend.deviantart.com/rss.xml"


def fetch_image_data(keyword: str, num_images: int) -> list[dict]:
    results: list[dict] = []
    offset = 0
    q = quote_plus(keyword)
    while len(results) < num_images:
        url = f"{_RSS_URL}?type=deviation&q={q}&offset={offset}&limit=60"
        feed = feedparser.parse(url)
        if not feed.entries:
            break
        for entry in feed.entries:
            if len(results) >= num_images:
                break
            img_url = _get_img_url(entry)
            if img_url:
                results.append({
                    "url": img_url,
                    "title": entry.get("title", "Untitled"),
                    "author": entry.get("author", "Unknown"),
                    "link": entry.get("link", ""),
                })
        if len(feed.entries) < 60:
            break
        offset += 60
    return results


def _get_img_url(entry) -> str | None:
    mc = getattr(entry, "media_content", None)
    if mc:
        for item in mc:
            if "image" in item.get("type", "") or item.get("medium") == "image":
                return item.get("url")
        return mc[0].get("url")
    enclosures = entry.get("enclosures", [])
    for enc in enclosures:
        if "image" in enc.get("type", ""):
            return enc.get("href") or enc.get("url")
    return None
