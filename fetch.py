import msal
import requests
import os

token=""
# -------------------
# Fetch OneDrive files
# -------------------
headers = {"Authorization": f"Bearer {token}"}
response = requests.get("https://graph.microsoft.com/v1.0/me/drive/root/children", headers=headers)

if response.status_code != 200:
    print("Error fetching OneDrive files:", response.status_code)
    print(response.json())
    exit(1)

files = response.json().get("value", [])
print("\n=== ONE DRIVE FILES ===")
for i, f in enumerate(files, start=1):
    print(f"{i}. Name: {f['name']}, ID: {f['id']}")


