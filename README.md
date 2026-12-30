# Meta's Ad Library API leaves out about 800 of 998 ads running in the US

![998 squares, one for each ad: 185 are blue, the ads Meta's official API covers](picture.png)

You want to follow a competitor's Facebook and Instagram ads, and Meta's official Ad Library API looks like the place to ask. For ordinary ads that run only in the United States, it is not. [Meta's own page](https://www.facebook.com/ads/library/api/) says so, in a note far down:

> Ads that did not reach any location in Brazil, the EU or the UK only return if they are about social issues, elections or politics.

How many ads is that? We checked 998 ads running in the US on 30 December 2026.

*We are Stratum ICS, and we sell a tool that reads the public Ad Library. We used it for this count. It comes near the end.*

## The count

We did not call the API itself. We looked at real ads and compared each one with Meta's rule.

We took ten plain searches in the public Ad Library, for active ads in the United States, and kept the first 100 ads of each. That made 998 different ads from 540 advertisers. When an ad was also shown in Brazil, the EU or the UK, the library usually says so, in an entry called "Transparency by location". These are the ads that have it:

| Search | Ads the API covers |
| --- | --- |
| protein powder | 5 of 100 |
| roof repair | 7 of 100 |
| dentist | 8 of 100 |
| mattress | 9 of 100 |
| meal kit | 15 of 100 |
| dog food | 17 of 98 |
| running shoes | 18 of 100 |
| credit card | 18 of 100 |
| skincare | 26 of 100 |
| online course | 62 of 100 |
| **All ten** | **185 of 998** |

None of the 998 was a political ad. The other 813, about four out of five, show no sign that the API covers them.

It depends on whom you follow. Online courses are sold to the whole world, so most of those ads are covered. Protein powder, roof repairs and dentists are sold at home, and hardly any are.

Then we looked for mistakes, with the same ten searches for the UK, Germany and Brazil. Among 9,455 different ads there, we found 164 of the 185, and 12 of our 813, so the API probably covers those 12 too. That is why the title says "about 800".

## What to use

**For political ads, and for ads in Brazil, the EU or the UK,** use the official API. It comes straight from Meta. You first confirm your identity and location, and Meta says that can take a few days.

**For a few competitors in the US,** open the [Ad Library](https://www.facebook.com/ads/library/) and look. It is free, and it shows the ads that are running now.

**For many advertisers, or the same ones every week,** use a tool that reads the public library. Ours is [Facebook Ads Library Scraper & API](https://apify.com/stratumics/facebook-ads-library-scraper) on Apify. It costs $0.70 per 1,000 ads on Apify's free plan, which comes with $5 of credit every month, and $0.60 on the Starter plan, plus $0.002 per run. The ten searches above cost about 72 cents on the free plan.

```python
import requests

ads = requests.post(
    "https://api.apify.com/v2/acts/stratumics~facebook-ads-library-scraper/run-sync-get-dataset-items",
    headers={"Authorization": "Bearer YOUR_APIFY_TOKEN"},
    json={"searchTerms": ["protein powder"], "country": "US", "maxAdsPerInput": 100},
    timeout=300,
).json()
for ad in ads[:10]:
    print(ad["startDate"], ad["pageName"], ad["title"], sep=" | ")
```

There are others like it in the Apify Store, so compare them on a brand you know. Meta restricts automated access in its terms, so decide first whether a tool like this is right for you or your company.

## Repeat the count

`count.py` runs the same ten searches and prints the table. It needs your Apify token in `APIFY_TOKEN` and costs about 72 cents. `ads.csv` has the 998 ads, with the places the library names for each one.

## What this count does not tell you

It was one day, ten searches and the first 100 ads of each. Other searches give other shares, as the table shows. If you have access to the API and it returns an ad that ran only in the US and is not political, please open an issue.

*Counted and written with Claude, Anthropic's AI. We sell our tool through Apify's store. We are not connected to Meta.*
