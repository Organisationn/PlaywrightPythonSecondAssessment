import os
from dotenv import load_dotenv
load_dotenv()
import pytest

@pytest.fixture(scope="session")
def base_url():
    return os.getenv("BASE_URL_PYTHON_SECOND")