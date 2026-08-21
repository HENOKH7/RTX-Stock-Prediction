"""Quick sanity check for NewsAPI connectivity.

- Reads API key from `.streamlit/secrets.toml` (NEWSAPI_KEY) or env vars.
- Avoids using `from_param` because some NewsAPI plans reject date filtering.
"""

from __future__ import annotations

import os
from pathlib import Path

from newsapi import NewsApiClient


def get_newsapi_key() -> str | None:
    key = os.getenv("NEWSAPI_KEY") or os.getenv("NEWS_API_KEY")
    if key:
        return key.strip()

    secrets_path = Path(__file__).resolve().parent / ".streamlit" / "secrets.toml"
    if secrets_path.exists():
        try:
            import tomllib  # Python 3.11+

            data = tomllib.loads(secrets_path.read_text(encoding="utf-8"))
            key2 = data.get("NEWSAPI_KEY")
            if isinstance(key2, str) and key2.strip():
                return key2.strip()
        except Exception:
            return None

    return None


NEWSAPI_KEY = get_newsapi_key()

print("Testing NewsAPI connection...")
if not NEWSAPI_KEY:
    raise SystemExit(
        "NEWSAPI_KEY not found. Set env var NEWSAPI_KEY or add it to .streamlit/secrets.toml"
    )

print(f"API Key: {NEWSAPI_KEY[:10]}...")

try:
    newsapi = NewsApiClient(api_key=NEWSAPI_KEY)
    
    # Test dengan query RTX Corporation
    print("\n🔍 Searching for: RTX Corporation")
    response = newsapi.get_everything(
        q='RTX Corporation',
        language='en',
        sort_by='publishedAt',
        page_size=5,
    )
    
    print(f"\n📊 Response Status: {response.get('status')}")
    print(f"📰 Total Results: {response.get('totalResults', 0)}")
    
    articles = response.get('articles', [])
    print(f"📄 Articles Retrieved: {len(articles)}")
    
    if articles:
        print("\n✅ SUCCESS! Sample berita:")
        for i, article in enumerate(articles[:3], 1):
            print(f"\n{i}. {article.get('title')}")
            print(f"   Source: {article.get('source', {}).get('name')}")
            print(f"   Published: {article.get('publishedAt')}")
    else:
        print("\n❌ No articles found")
        print(f"Full response: {response}")
        
except Exception as e:
    print(f"\n❌ ERROR: {str(e)}")
    print(f"Error type: {type(e).__name__}")
