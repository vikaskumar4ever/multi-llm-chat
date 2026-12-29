from dotenv import load_dotenv

from app.infrastructure.providers import PROVIDERS
from app.presentation.cli import run

if __name__ == "__main__":
    load_dotenv()
    run(PROVIDERS)
