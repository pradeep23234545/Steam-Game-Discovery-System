# Steam Game Discovery System - Deployment Guide

## Deploy on Streamlit Community Cloud

The project is in the public GitHub repository pradeep23234545/Steam-Game-Discovery-System. The app entrypoint is app.py, and runtime packages are listed in requirements.txt.

1. Open https://share.streamlit.io/ and sign in with GitHub.
2. Choose Create app.
3. Select repository pradeep23234545/Steam-Game-Discovery-System, branch main, and file path app.py.
4. In Advanced settings, choose Python 3.12. The app uses an exchange-rate default of 82 INR per USD, so no secret is required. If you want to override it, add this to the Secrets field:

   USD_TO_INR = 82.0

5. Click Deploy and wait for the build logs to finish. Streamlit will show the app URL when it is ready.

After the first deployment, Community Cloud watches the connected GitHub branch and updates the app when new commits are pushed. The GitHub Actions workflow checks dependencies, lint, security, and tests; it does not deploy the app.

## Run locally

Create and activate a virtual environment, then install and run:

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    streamlit run app.py

## Run with Docker

Build and start the container:

    docker build -t steam-game-discovery:latest .
    docker run -d --name steam-discovery -p 8501:8501 --read-only --cap-drop=ALL --security-opt=no-new-privileges:true steam-game-discovery:latest

## Troubleshooting

- If the build fails, open the app's Manage app page and review the build logs.
- Confirm the repository is connected to your Streamlit account and the app uses branch main with entrypoint app.py.
- The app reads steam.csv from the repository root. Keep that file in the repository.
- For local custom exchange rates, set the USD_TO_INR environment variable or add the value to .streamlit/secrets.toml. Never commit the real secrets.toml file.
