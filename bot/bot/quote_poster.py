import json
import logging
import random
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)

class QuotePoster:
    def __init__(self, twitter_api, db, openai_helper):
        self.twitter_api = twitter_api
        self.db = db
        self.openai_helper = openai_helper
        self.quotes_file = Path("data/quotes.json")
        self._load_quotes()
    
    def _load_quotes(self):
        if self.quotes_file.exists():
            with open(self.quotes_file, 'r') as f:
                self.quotes_data = json.load(f)
        else:
            self.quotes_data = {"Motivation": ["Just start! - Unknown"]}
    
    def get_daily_quote(self):
        categories = list(self.quotes_data.keys())
        if not categories:
            return None
        
        category = random.choice(categories)
        quotes = self.quotes_data[category]
        return random.choice(quotes)
    
    def post_daily_quote(self):
        try:
            quote = self.get_daily_quote()
            if not quote:
                logger.error("No quote found!")
                return False
            
            tweet_text = f'"{quote}"\n\n#Motivation #DailyQuote'
            tweet_id = self.twitter_api.post_tweet(tweet_text)
            
            if tweet_id:
                logger.info(f"Quote posted: {tweet_id}")
                return True
            return False
            
        except Exception as e:
            logger.error(f"Error posting quote: {e}")
            return False