# Google Drive Backup Setup Guide

To enable Google Drive backups for OpenAuth, you need to create a `client_secrets.json` file. This tells Google that OpenAuth is a trusted application on your computer.

Follow these exact steps:

1.  **Open the Google Cloud Console**:
    *   Click this link: [https://console.cloud.google.com/](https://console.cloud.google.com/)
    *   Sign in with your Google account.

2.  **Create a Project**:
    *   Click the project dropdown (top left, usually says "Select a project").
    *   Click **"New Project"**.
    *   Name it `OpenAuth` and click **"Create"**.

3.  **Enable Google Drive API**:
    *   In the search bar at the top, type `Google Drive API`.
    *   Click on **"Google Drive API"** in the results.
    *   Click **"Enable"**.

4.  **Configure Consent Screen**:
    *   Go to **"APIs & Services" > "OAuth consent screen"** (left menu).
    *   Select **"External"** and click **"Create"**.
    *   **App Name**: `OpenAuth`
    *   **User support email**: Select your email.
    *   **Developer contact information**: Enter your email.
    *   Click **"Save and Continue"** until you are finished (you can skip Scopes and Test Users for now, or add yourself as a test user if prompted).
    *   **Important**: Go back to "OAuth consent screen" and click **"Publish App"** (or keep it in Testing and add your email to "Test Users"). **Publishing is easier.**

5.  **Create Credentials**:
    *   Go to **"APIs & Services" > "Credentials"**.
    *   Click **"+ CREATE CREDENTIALS"** > **"OAuth client ID"**.
    *   **Application type**: Select **"Desktop app"**.
    *   **Name**: `OpenAuth Client`.
    *   Click **"Create"**.

6.  **Download the File**:
    *   You will see a popup "OAuth client created".
    *   Click the **"DOWNLOAD JSON"** button (it looks like a download icon).
    *   Save the file as `client_secrets.json` in your OpenAuth folder: `c:\Users\Abdul\Desktop\openauth\`.

7.  **Done!**
    *   Run the backup command again. It will now open a browser window for you to login.
