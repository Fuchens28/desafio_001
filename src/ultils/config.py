import os
from dotenv import load_dotenv
from dataclasses import dataclass

load_dotenv()

@dataclass
class Config:
    ENDPOINT: str = os.getenv("ENDPOINT", "")
    KEY: str = os.getenv("SUBSCRIPTION_KEY", "")
    AZURE_STORAGE_CONNECTION_STRING: str = os.getenv("AZURE_STORAGE_CONNECTION_STRING", "")
    CONTAINER_NAME: str = os.getenv("CONTAINER_NAME", "")

