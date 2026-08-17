import tweepy
import logging
from config import Config

logger = logging.getLogger(__name__)

class TwitterAPI:
    def __init__(self):
        self.client = tweepy.Client(
            bearer_token=Config.TWITTER_BEARER_TOKEN,
            consumer_key=Config.TWITTER_API_KEY,
            consumer_secret=Config.TWITTER_API_SECRET,
            access_token=Config.TWITTER_ACCESS_TOKEN,
            access_token_secret=Config.TWITTER_ACCESS_TOKEN_SECRET,
            wait_on_rate_limit=True
        )
    
    def post_tweet(self, text):
        try:
            response = self.client.create_tweet(text=text)
            tweet_id = response.data['id']
            logger.info(f"Tweet posted: {tweet_id}")
            print(f"Tweet API response: {response}")  # Print full response for debugging
            return tweet_id
        except Exception as e:
            logger.error(f"Tweet error: {e}")
            print(f"Tweet error: {e}")  # Print error for debugging
            return None