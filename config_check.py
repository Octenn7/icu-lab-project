import os
from dotenv import load_dotenv
load_dotenv()
db_password = os.getenv("DB_PASSWORD")
if db_password is None:
    raise ValueError("Missing DB_PASSWORD")
print("DB secret loaded safely.")
try:
    with open("missing_ward.txt", "r", encoding="utf-8") as file:
        content=file.read()
except FileNotFoundError:
    print("Ward file not found")