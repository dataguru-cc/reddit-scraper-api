"""Reddit scraper API: DataGuru Python SDK example.

Runs DataGuru's Reddit APIs and prints the JSON they return:
  - Reddit Comments: $0.0012 per successful request ($1.20 per 1,000)
  - Reddit Post: $0.0054 per successful request ($5.40 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py reddit-comments
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def reddit_comments(dg):
    """Reddit Comments: Scrape complete nested comment trees and replies from a Reddit post or discussion thread."""
    return dg.call(
        "reddit-comments",
        url="https://www.reddit.com/r/webdev/comments/1xz4eyx/does_anyone_else_look_back_so_fondly_on_the_days/",
    )


def reddit_post(dg):
    """Reddit Post: Scrape Reddit posts, subreddits, user profiles and listing pages with metrics, flairs, and metadata."""
    return dg.call(
        "reddit-post",
        url="https://www.reddit.com/r/webdev/",
    )


EXAMPLES = {
    "reddit-comments": reddit_comments,
    "reddit-post": reddit_post,
}
DEFAULT = ['reddit-comments', 'reddit-post']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
