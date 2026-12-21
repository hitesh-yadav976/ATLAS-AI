import os
import rius
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("RIUS_API_KEY")

if not api_key:
    raise ValueError("RIUS_API_KEY is missing from .env")

client = rius.init(
    api_key=api_key,
    service_name="atlas-ai-test"
)

@rius.observe
def test_function():
    print("Rius test function executed!")
    return "Rius is working!"

try:
    result = test_function()
    print(result)
    print("Test trace created!")
finally:
    client.shutdown()