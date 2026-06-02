# onedrive-file-fetcher
A Python application that authenticates users with Microsoft Azure AD using MSAL Device Code Flow and accesses OneDrive files through Microsoft Graph API for listing and downloading files.


# OneDrive File Fetcher

A Python application that authenticates Microsoft users using Azure AD and Microsoft Authentication Library (MSAL), then accesses OneDrive files through Microsoft Graph API.

## Features

* Microsoft Azure Authentication
* MSAL Device Code Flow
* Microsoft Graph API Integration
* List OneDrive Files
* Download Files from OneDrive
* Secure Credential Management using Environment Variables

## Technologies Used

* Python
* Microsoft Graph API
* Azure Active Directory
* MSAL
* Requests
* Flask

## Installation

```bash
git clone https://github.com/yourusername/onedrive-file-fetcher.git

cd onedrive-file-fetcher

pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file:

```env
CLIENT_ID=your_client_id
CLIENT_SECRET=your_client_secret
TENANT_ID=your_tenant_id
REDIRECT_URI=http://localhost:5000/auth/callback
FLASK_SECRET_KEY=your_secret_key
```

## Run

```bash
python main.py
```

## Skills Demonstrated

* OAuth 2.0 Authentication
* Microsoft Graph API
* Cloud Integration
* REST APIs
* Python Automation
* Secure Credential Management

## Disclaimer

This project is intended for educational and learning purposes.
