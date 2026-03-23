import logging

from src.scraper.base import BaseScraper

logger = logging.getLogger("twitter_bot.scraper")


class CommunityScraper(BaseScraper):
    """Twitter/X scraper using twikit library (no API key required)."""

    def __init__(self):
        self._client = None

    async def _get_client(self):
        if self._client is None:
            from twikit import Client

            self._client = Client("en-US")
            # For V1, twikit requires cookies for auth.
            # Cookies will be loaded from file if available.
            try:
                self._client.load_cookies("twikit_cookies.json")
                logger.info("Loaded twikit cookies from file")
            except Exception:
                logger.warning(
                    "No twikit cookies found. Run cookie setup first. "
                    "Scraper will return empty results until authenticated."
                )
        return self._client

    async def scrape_kol(self, handle: str) -> list[dict]:
        try:
            client = await self._get_client()
            # Remove @ prefix if present
            clean_handle = handle.lstrip("@")

            # Search for recent tweets from this user
            tweets = await client.search_tweet(f"from:{clean_handle}", product="Latest", count=10)

            results = []
            for tweet in tweets:
                results.append({
                    "author_handle": f"@{clean_handle}",
                    "content": tweet.text or "",
                    "engagement_metrics": {
                        "likes": tweet.favorite_count or 0,
                        "retweets": tweet.retweet_count or 0,
                        "replies": tweet.reply_count or 0,
                        "views": tweet.view_count or 0,
                    },
                })
            logger.info("Scraped %d tweets from %s", len(results), handle)
            return results

        except Exception as e:
            logger.error("Failed to scrape KOL %s: %s", handle, e)
            return []

    TRENDING_QUERIES = [
        ("crypto", "crypto"),
        ("bitcoin OR btc", "bitcoin"),
        ("ethereum OR eth", "ethereum"),
        ("defi", "defi"),
        ("solana OR sol", "solana"),
        ("nft", "nft"),
        ("airdrop", "airdrop"),
    ]

    async def scrape_trending(self) -> list[dict]:
        try:
            client = await self._get_client()
            all_results = []

            for query, topic in self.TRENDING_QUERIES:
                try:
                    tweets = await client.search_tweet(query, product="Top", count=5)
                    for tweet in tweets:
                        all_results.append({
                            "author_handle": f"@{tweet.user.screen_name}" if tweet.user else "@unknown",
                            "content": tweet.text or "",
                            "engagement_metrics": {
                                "likes": tweet.favorite_count or 0,
                                "retweets": tweet.retweet_count or 0,
                                "replies": tweet.reply_count or 0,
                                "views": tweet.view_count or 0,
                            },
                            "trend_topic": topic,
                        })
                except Exception as e:
                    logger.warning("Failed to scrape trending query '%s': %s", query, e)

            logger.info("Scraped %d trending tweets across %d topics", len(all_results), len(self.TRENDING_QUERIES))
            return all_results

        except Exception as e:
            logger.error("Failed to scrape trending: %s", e)
            return []
