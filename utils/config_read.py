import os
from dotenv import load_dotenv

load_dotenv()

class ConfigReader:

    BASE_URL = os.getenv("BASE_URL")
    BROWSER = os.getenv("BROWSER")
    HEADLESS = os.getenv("HEADLESS")
    IMPLICIT_WAIT = int(os.getenv("IMPLICIT_WAIT", 15))
    USERNAME = os.getenv("MIQUSERNAME")
    PASSWORD = os.getenv("MIQPASSWORD")