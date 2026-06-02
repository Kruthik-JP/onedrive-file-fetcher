import msal
import requests

# -------------------
# App credentials
# -------------------
CLIENT_ID = 
TENANT_ID = 
REDIRECT_URI =  # Must match Azure app registration
SCOPES = ["User.Read", "Files.Read"]  # Delegated permissions

# -------------------
# MSAL Public Client
# -------------------
app = msal.PublicClientApplication(
    client_id=CLIENT_ID,
    authority=f"https://login.microsoftonline.com/{TENANT_ID}"
)

# -------------------
# Device Code Flow
# -------------------
flow = app.initiate_device_flow(scopes=SCOPES)
if "user_code" not in flow:
    raise ValueError("Failed to create device flow")

print("=== DEVICE LOGIN ===")
print(flow["message"])  # Instructions: visit URL + enter code

# Wait for user to authenticate
result = app.acquire_token_by_device_flow(flow)

if "access_token" not in result:
    print("Failed to acquire token:", result.get("error_description"))
    exit(1)

token = result["access_token"]
print("\n=== ACCESS TOKEN ===")
print(token)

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

# -------------------
# Select and download a file
# -------------------
choice = input("\nEnter the number of the file to download: ")
try:
    choice_idx = int(choice) - 1
    file = files[choice_idx]
except:
    print("Invalid choice")
    exit(1)

file_id = file['id']
file_name = file['name']
download_url = f"https://graph.microsoft.com/v1.0/me/drive/items/{file_id}/content"

print(f"\nDownloading '{file_name}'...")
download_resp = requests.get(download_url, headers=headers)
if download_resp.status_code == 200:
    with open(file_name, "wb") as f:
        f.write(download_resp.content)
    print(f"File downloaded successfully: {file_name}")
else:
    print("Failed to download file:", download_resp.status_code)
    print(download_resp.json())
