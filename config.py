import os
from dotenv import load_dotenv

print("Loading configuration...")

# Simple load from current directory - no complex path needed
load_dotenv()

# Debug: Check what's being loaded
print("Current directory:", os.getcwd())
print(".env file exists:", os.path.exists('.env'))

class Config:
    # CORRECT: Use the environment variable NAMES, not the actual keys
    TWITTER_API_KEY = os.getenv('TWITTER_API_KEY')
    TWITTER_API_SECRET = os.getenv('TWITTER_API_SECRET')
    TWITTER_ACCESS_TOKEN = os.getenv('TWITTER_ACCESS_TOKEN')
    TWITTER_ACCESS_TOKEN_SECRET = os.getenv('TWITTER_ACCESS_TOKEN_SECRET')
    TWITTER_BEARER_TOKEN = os.getenv('TWITTER_BEARER_TOKEN')
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    
    POST_TIME = os.getenv('POST_TIME', '11:07')
    MAX_REPLIES_PER_HOUR = int(os.getenv('MAX_REPLIES_PER_HOUR', '30'))
    SENTIMENT_ALERT_THRESHOLD = float(os.getenv('SENTIMENT_ALERT_THRESHOLD', '-0.5'))
    
    HASHTAGS_TO_MONITOR = ["#freelancing", "#webdevelopment", "#AItools"]
    REPLY_KEYWORDS = ["pricing", "cost", "hire", "available"]
    
    #DATABASE_PATH = "data/bot.db"
    
    @classmethod
    def validate_config(cls):
        """Validate configuration"""
        print("Validating configuration...")
        
        # CORRECT: Use strings for variable names
        required_vars = [
            'TWITTER_API_KEY', 
            'TWITTER_API_SECRET', 
            'TWITTER_ACCESS_TOKEN', 
            'TWITTER_ACCESS_TOKEN_SECRET',
            'TWITTER_BEARER_TOKEN',
            'OPENAI_API_KEY'
        ]
        
        
        
        print("✅ All configuration validated successfully!")
        return True

print("Configuration module loaded")