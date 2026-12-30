# Reddit Scraper API

Scrape Reddit with a JSON API. This repo has working Python examples for DataGuru's Reddit scraper APIs: Reddit Comments and Reddit Post.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Reddit APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Reddit Comments](#reddit-comments) | Scrape complete nested comment trees and replies from a Reddit post or discussion thread. | $0.0012 | [https://dataguru.cc/apis/reddit-comments/](https://dataguru.cc/apis/reddit-comments/) |
| [Reddit Post](#reddit-post) | Scrape Reddit posts, subreddits, user profiles and listing pages with metrics, flairs, and metadata. | $0.0054 | [https://dataguru.cc/apis/reddit-post/](https://dataguru.cc/apis/reddit-post/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/reddit-scraper-api.git
cd reddit-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py reddit-comments
```

## Examples

Every example covers all 2 Reddit APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O reddit.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Reddit Comments

Scrape complete nested comment trees and replies from a Reddit post or discussion thread.

- Endpoint: `POST https://api.dataguru.cc/api/v1/reddit/comments`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/reddit-comments/
- Documentation: https://dataguru.cc/documentation/reddit-comments/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of root comment threads to extract. Default: `10`. |
| `url` | string | yes | Reddit post URL (e.g. https://www.reddit.com/r/webdev/comments/1xaevy8/...) |

**Response fields:** `post_id`, `comments`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/reddit/comments" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.reddit.com/r/webdev/comments/1xz4eyx/does_anyone_else_look_back_so_fondly_on_the_days/"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "comment_trees": {
    "post_id": "1234567890",
    "comments": [
      {
        "author": "string",
        "markdown_content": "string",
        "upvotes": 0,
        "distinguished_status": "string",
        "awards": [
          "string"
        ],
        "replies": []
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Reddit Comments",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Reddit Post

Scrape Reddit posts, subreddits, user profiles and listing pages with metrics, flairs, and metadata.

- Endpoint: `POST https://api.dataguru.cc/api/v1/reddit/post`
- Price: $0.0054 per successful request ($5.40 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/reddit-post/
- Documentation: https://dataguru.cc/documentation/reddit-post/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of posts to return for listing/feed pages. Default: `10`. |
| `url` | string | yes | Reddit post, subreddit, or user profile URL / path (e.g. https://www.reddit.com/r/webdev/comments/1xaevy8/...) |

**Response fields:** `post_id`, `title`, `self_text_markdown`, `subreddit_name`, `author_username`, `upvote_score`, `upvote_ratio_pct`, `total_comments`, `url_link_domain`, `crosspost_count`, `post_flair`, `spoiler`, `nsfw`, `pinned_stickied`, `post_type`, `created_timestamp`, `post_url`, `content_url`, `subreddit_id`, `author_id`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/reddit/post" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.reddit.com/r/webdev/"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "posts_and_subreddits": [
    {
      "post_id": "1ykzaip",
      "title": "Is the fireship channel getting paid to post fake benchmarks?",
      "self_text_markdown": "",
      "subreddit_name": "r/webdev",
      "author_username": "u/Distinct_Bowl8566",
      "upvote_score": 213,
      "upvote_ratio_pct": 85,
      "total_comments": 75,
      "url_link_domain": "reddit.com",
      "crosspost_count": 0,
      "post_flair": "Discussion",
      "spoiler": false,
      "nsfw": false,
      "pinned_stickied": true,
      "post_type": "gallery",
      "created_timestamp": "2026-12-14T21:54:13.931000+0000",
      "post_url": "https://www.reddit.com/r/webdev/comments/1ykzaip/is_the_fireship_channel_getting_paid_to_post_fake/",
      "content_url": "https://www.reddit.com/gallery/1ykzaip",
      "subreddit_id": "t5_2qs0q",
      "author_id": "t2_rlco5d4dd"
    },
    {
      "post_id": "1y7s8zm",
      "title": "The 2nd Google Result for \"PHP Obfuscator\" Injects Malware Into Your Code",
      "self_text_markdown": "",
      "subreddit_name": "r/webdev",
      "author_username": "u/tainvie",
      "upvote_score": 3154,
      "upvote_ratio_pct": 99,
      "total_comments": 221,
      "url_link_domain": "reddit.com",
      "crosspost_count": 0,
      "post_flair": "",
      "spoiler": false,
      "nsfw": false,
      "pinned_stickied": true,
      "post_type": "gallery",
      "created_timestamp": "2026-11-28T18:00:59.449000+0000",
      "post_url": "https://www.reddit.com/r/webdev/comments/1y7s8zm/the_2nd_google_result_for_php_obfuscator_injects/",
      "content_url": "https://www.reddit.com/gallery/1y7s8zm",
      "subreddit_id": "t5_2qs0q",
      "author_id": "t2_fh68tnqh"
    },
    {
      "post_id": "1yl3rlr",
      "title": "Should I continue with my degree",
      "self_text_markdown": "Im 25 in community college i wanted to be a programmer and decided on web dev should I still presue this industry with on the rise i dont know what else I want to do job wise nothing else really interests me",
      "subreddit_name": "r/webdev",
      "author_username": "u/Sea-Split-3996",
      "upvote_score": 35,
      "upvote_ratio_pct": 80,
      "total_comments": 61,
      "url_link_domain": "self.webdev",
      "crosspost_count": 0,
      "post_flair": "Discussion",
      "spoiler": false,
      "nsfw": false,
      "pinned_stickied": true,
      "post_type": "text",
      "created_timestamp": "2026-12-15T01:17:13.340000+0000",
      "post_url": "https://www.reddit.com/r/webdev/comments/1yl3rlr/should_i_continue_with_my_degree/",
      "content_url": "https://www.reddit.com/r/webdev/comments/1yl3rlr/should_i_continue_with_my_degree/",
      "subreddit_id": "t5_2qs0q",
      "author_id": "t2_v7lq9csl"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Reddit Post",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
