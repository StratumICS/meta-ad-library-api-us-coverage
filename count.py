"""Ten searches in the public Ad Library: how many ads running in the US were also shown in Brazil, the EU or the UK?"""
import os
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote

import requests

SEARCHES = ["running shoes", "protein powder", "mattress", "skincare", "online course",
            "meal kit", "roof repair", "dentist", "credit card", "dog food"]
TOOL = "https://api.apify.com/v2/acts/stratumics~facebook-ads-library-scraper/run-sync-get-dataset-items"
LIBRARY = ("https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US"
           "&search_type=keyword_unordered&q=")
KEY = os.environ["APIFY_TOKEN"]


def ads_for(search):
    answer = requests.post(
        TOOL,
        headers={"Authorization": f"Bearer {KEY}"},
        json={"urls": [{"url": LIBRARY + quote(search)}], "count": 100, "scrapeAdDetails": True},
        timeout=300,
    )
    answer.raise_for_status()
    return answer.json()


with ThreadPoolExecutor(len(SEARCHES)) as pool:
    results = dict(zip(SEARCHES, pool.map(ads_for, SEARCHES)))

seen, covered_in_all = set(), 0
for search, ads in results.items():
    new = [ad for ad in ads if ad["ad_archive_id"] not in seen]
    seen.update(ad["ad_archive_id"] for ad in new)
    # The library names the places an ad was shown in: br_transparency, eu_transparency, uk_transparency.
    covered = sum(any((ad.get("transparency_by_location") or {}).values()) for ad in new)
    covered_in_all += covered
    print(f"{search:16} {covered:3} of {len(new)}")
print(f"{'all':16} {covered_in_all:3} of {len(seen)}")
