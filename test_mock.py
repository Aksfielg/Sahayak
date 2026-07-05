import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from core import llm_client, db

print("Testing DB initialization...")
db.init_db()
print("DB check complete.")

print("\nTesting LLM mock mode...")
res = llm_client.generate("Hello world")
print(f"Normal response: {res}")

print("\nTesting LLM mock mode (JSON)...")
res_json = llm_client.generate("Hello world", json_mode=True)
print(f"JSON response: {res_json}")

print("\nAll tests ran successfully!")
