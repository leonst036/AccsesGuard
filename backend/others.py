import os
import dotenv

dotenv.load_dotenv()

def dprint(message):
    """Print a message only when debug mode is active"""
    if os.getenv("DEBUG_MODE"):
        print("[DBUG] " + message)
