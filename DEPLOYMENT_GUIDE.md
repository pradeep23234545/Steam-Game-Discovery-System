# Steam Game Discovery System — Deployment Guide

## Quick Start

### Local Development
```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Run locally
streamlit run app.py --server.port=8501
```

### Docker Deployment
```bash
# Build image
docker build -t steam-game-discovery:latest .

# Run container
docker run -d \
  --name steam-discovery \
  -p 8501:8501 \
  --read-only \
  --cap-drop=ALL \
  --security-opt=no-new-privileges:true \
  steam-game-discovery:latest
```

---

## Streamlit Cloud Deployment

### Prerequisites
1. GitHub repository with this code
2. Streamlit Cloud account (share.streamlit.io)

### Steps

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Steam Game Discovery System"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/steam-game-discovery.git
   git push -u origin main
   ```

2. **Configure Streamlit Cloud**
   - Go to https://share.streamlit.io/
   - Click "New app"
   - Connect GitHub repository
   - Set branch: `main`
   - Main file path: `app.py`
   - Click "Advanced settings" → Add secrets:

3. **Add Secrets in Streamlit Cloud**
   ```
   # .streamlit/secrets.toml (in Streamlit Cloud UI)
   USD_TO_INR = 82.0
   ```

4. **Deploy**
   - Click "Deploy"
   - Wait for build to complete
   - Your app will be live at `https://YOUR_APP_NAME.streamlit.app`

---

## GitHub Actions CI/CD

The `.github/workflows/ci.yml` pipeline runs on every push:

| Job | Purpose |
|-----|---------|
| `lint-and-test` | Ruff linting, Bandit security scan, pytest unit tests |
| `security-audit` | pip-audit dependency vulnerability scan |
| `docker-build` | Build Docker image, Trivy container scan, health check test |
| `deploy-streamlit-cloud` | Auto-deploy to Streamlit Cloud (on main branch) |

### Required GitHub Secrets
Add these in GitHub repo Settings → Secrets and variables → Actions:

| Secret | Description |
|--------|-------------|
| `STREAMLIT_CLOUD_API_KEY` | From Streamlit Cloud account settings |

---

## Security Hardening Applied

### Code Level (P0/P1 Complete ✅)
- [x] **XSS eliminated**: All `unsafe_allow_html` sanitized with `bleach.clean()`
- [x] **SSRF mitigated**: AppID allowlist (100000-999999) + Steam CDN domain validation
- [x] **XSRF enabled**: `enableXsrfProtection = true` in config
- [x] **Config externalized**: `USD_TO_INR` from environment/secrets
- [x] **Error handling**: Generic user messages, detailed server logging

### Container Level (Dockerfile)
- [x] **Multi-stage build**: Separate builder/runtime stages
- [x] **Non-root user**: `appuser` (UID 1000)
- [x] **Read-only filesystem**: `--read-only` flag
- [x] **Dropped capabilities**: `--cap-drop=ALL`
- [x] **No new privileges**: `--security-opt=no-new-privileges:true`
- [x] **Health check**: `/_stcore/health` endpoint

### CI/CD Level
- [x] **Bandit SAST** on every PR
- [x] **pip-audit** dependency scanning
- [x] **Trivy** container vulnerability scanning
- [x] **Test gate** before deploy

---

## Post-Deployment Verification

```bash
# Check health endpoint
curl https://YOUR_APP.streamlit.app/_stcore/health

# Verify security headers (if using reverse proxy)
curl -I https://YOUR_APP.streamlit.app
```

Expected response: `200 OK` with `Content-Type: application/json`

---

## Configuration Reference

### Environment Variables
| Variable | Default | Description |
|----------|---------|-------------|
| `USD_TO_INR` | `82` | Exchange rate for price conversion |
| `STREAMLIT_SERVER_PORT` | `8501` | Server port |
| `STREAMLIT_SERVER_ADDRESS` | `0.0.0.0` | Bind address |
| `STREAMLIT_SERVER_HEADLESS` | `true` | Headless mode |

### Streamlit Config Files
| File | Environment | Key Settings |
|------|-------------|--------------|
| `.streamlit/config.toml` | Local/Docker | XSRF=true, CORS=false |
| `.streamlit/config_cloud.toml` | Streamlit Cloud | XSRF=true, CORS=false, maxUploadSize=200 |

---

## Troubleshooting

### Build Fails on Streamlit Cloud
1. Check `requirements.txt` for incompatible packages
2. Verify Python version compatibility (3.11 recommended)
3. Check build logs for specific errors

### Health Check Fails
```bash
# Test locally
curl http://localhost:8501/_stcore/health

# Check container logs
docker logs steam-discovery
```

### App Doesn't Load Data
1. Ensure `steam.csv` is in repo (or download at runtime)
2. Check file path in `config.py`: `CSV_PATH = ROOT_DIR / "steam.csv"`
3. Verify CSV has required columns: `appid, name, genres, price, positive_ratings, negative_ratings, average_playtime, languages`

---

## Files Summary

```
├── app.py                      # Main Streamlit application
├── config.py                   # Configuration (USD_TO_INR from env)
├── data/
│   ├── loader.py              # Data loading with logging
│   ├── filters.py             # Filtering logic
│   └── recommend.py           # Recommendation engine
├── utils/
│   ├── image.py               # Image validation (SSRF protected)
│   ├── description.py         # Description generator
│   └── pca.py                 # PCA similarity map
├── tests/                      # 11 unit tests
├── .streamlit/
│   ├── config.toml            # Local/Docker config (XSRF enabled)
│   ├── config_cloud.toml      # Streamlit Cloud config
│   └── secrets.toml.example   # Secrets template
├── Dockerfile                  # Hardened multi-stage build
├── .github/workflows/ci.yml    # CI/CD pipeline
├── requirements.txt            # Pinned dependencies
└── steam.csv                   # Dataset (9,540 games)
```

---

## Next Steps (Optional P2 Enhancements)

1. **Dependency audit**: Run `pip-audit` and pin vulnerable packages
2. **SBOM generation**: Add `cyclonedx-bom` to CI pipeline
3. **Reverse proxy**: Add nginx with CSP headers for defense-in-depth
4. **Monitoring**: Add Prometheus metrics endpoint
5. **Rate limiting**: Add request throttling for image validation

---

*Last updated: 2026-12-05 — P0/P1 security remediation complete, deployment-ready*