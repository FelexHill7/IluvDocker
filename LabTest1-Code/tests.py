import requests
import json
import time

RECEIPT_SERVICE_URL = "http://localhost:5000/api/receipt"
RULES_SERVICE_URL = "http://localhost:5001/api/rules"

time.sleep(5)

with open("data/receipts.json", "r") as f:
    receipts = json.load(f)

for receipt in receipts:
    requests.post(RECEIPT_SERVICE_URL, json=receipt)

print("Receipts uploaded.")

response = requests.get(RULES_SERVICE_URL)
rules = response.json()

for rule in rules:
    print(f"Rule: {rule['antecedents']} -> {rule['consequents']} (confidence: {rule['confidence']:.2f})")