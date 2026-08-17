import logging
import sys
import os
from dotenv import load_dotenv
import randfacts

print("Current working directory:", os.getcwd())

sys.path.insert(0, os.path.dirname(__file__))
import imghdr

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Test 1: Check .env file
load_dotenv()
if os.getenv('TWITTER_API_KEY'):
    print(".env file loaded successfully")
else:
    print(".env file missing or empty")

try:
    import tweepy
    print("tweepy imported")
except ImportError:
    print("tweepy not installed")

print("\nReady to run the bot!")

from config import Config
Config.validate_config()
from utils.twitter_api import TwitterAPI

api = TwitterAPI()

# Get a random fact from randfacts
try:
    fact = randfacts.get_fact()
    print(f"Random fact: {fact}")
except Exception as e:
    print(f"Error getting fact: {e}")
    fact = None

if fact:
    tweet_text = f'This is a test tweet for my twitter bot.\n\nRandom Fact: {fact}\n#RandomFact #DidYouKnow'
    print(f"Tweet to be posted: {tweet_text}")
    tweet_id = api.post_tweet(tweet_text)
    if tweet_id:
        print(f"Fact posted: {tweet_id}")
    else:
        print("Failed to post tweet.")
        print("Check your Twitter API credentials, Twitter API access level, and ensure your account is approved for posting.")
        print("\nTROUBLESHOOTING STEPS:")
        print("1. Go to https://developer.twitter.com/en/portal/dashboard and select your app.")
        print("2. Make sure App permissions are set to 'Read and Write'.")
        print("3. Regenerate your Access Token and Access Token Secret if you changed permissions.")
        print("4. Update your .env file with the new credentials:")
        print("   - TWITTER_API_KEY (API Key / Client ID)")
        print("   - TWITTER_API_SECRET (API Secret / Client Secret)")
        print("   - TWITTER_ACCESS_TOKEN")
        print("   - TWITTER_ACCESS_TOKEN_SECRET")
        print("   - TWITTER_BEARER_TOKEN")
        print("5. Save the .env file and restart your script.")
        print("6. If you still have issues, check your Twitter developer account for any restrictions or errors.")
else:
    print("No fact to post.")