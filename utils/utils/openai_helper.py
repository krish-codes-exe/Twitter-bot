import openai
import logging
from config import Config

logger = logging.getLogger(__name__)

class OpenAIHelper:
    def __init__(self):
        self.client = openai.OpenAI(api_key=Config.OPENAI_API_KEY)