# Automating the API Lifecycle: CI/CD Pipeline

## Chosen Tools
- **API Framework:** Python + FastAPI
- **Testing Framework:** pytest + HTTPX (`TestClient`)
- **CI/CD Platform:** GitHub Actions (`.github/workflows/ci-cd.yml`)
- **Deployment Target:** Render Web Service

## Pipeline Walkthrough
`Push to main / feature/*` → `Checkout Code` → `Install Dependencies & Build Check` → `Run Unit & Integration Tests` → `Package & Upload Zip Artifact` → *(Gate: main branch only)* → `Trigger Render Deploy Hook` → `Post-Deployment /health Verification`

1. **Trigger:** Runs automatically on pushes to `main` or `feature/*`, pull requests targeting `main`, or via manual trigger (`workflow_dispatch`).
2. **Build & Validate:** Sets up Python 3.11, installs dependencies from `requirements.txt`, and runs `python -m compileall app` to verify syntax.
3. **Automated Testing:** Executes all unit tests (`tests/test_unit.py`) and integration tests (`tests/test_integration.py`). If any test fails, the pipeline halts immediately.
4. **Artifact Creation:** Bundles the verified API into `dist/api-release.zip` and uploads it as a GitHub Actions artifact.
5. **Gated Deployment:** Runs only when CI passes on the `main` branch. Calls the Render Deploy Hook stored in GitHub Secrets.
6. **Health Verification:** Polls the live `/health` endpoint until it returns HTTP `200 OK` to confirm the service is reachable.

## How to Manually Trigger the Pipeline
1. Open this repository on GitHub and click the **Actions** tab.
2. Select **API CI/CD Pipeline** from the left sidebar.
3. Click the **Run workflow** dropdown button on the right.
4. Select the `main` branch and click **Run workflow**.