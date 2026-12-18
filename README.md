# Unit Converter CI/CD Pipeline (Flask + Docker + Harness CI)

A simple Unit Converter web application built with **Python (Flask)**, tested with **pytest**, containerized with **Docker**, and automated with **Harness CI** (`build-and-test` on every branch/PR, `build-and-push` to Docker Hub on `main`).

---

## Project Structure

```text
unit-converter-cicd/
├── .harness/
│   └── ci-cd-pipeline.yaml # Harness CI 2-stage pipeline (build-and-test, build-and-push)
├── templates/
│   └── index.html          # Clean web UI (Celsius/Fahrenheit, km/miles)
├── tests/
│   └── test_converter.py   # 13 automated unit & endpoint tests (pytest)
├── app.py                  # Flask web server + /health endpoint (port 8080)
├── converter.py            # Pure conversion functions for easy unit testing
├── Dockerfile              # Container image running the app on port 8080
├── pytest.ini              # Pytest configuration (sets pythonpath)
├── requirements.txt        # Flask and pytest
├── .dockerignore
├── .gitignore
└── README.md
```

---

## Local Setup (Windows / VS Code)

1. **Create and activate a virtual environment**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```
3. **Run automated unit tests (and generate JUnit XML)**
   ```powershell
   pytest --junitxml=test-results/junit.xml -v
   ```
4. **Run the web app**
   ```powershell
   python app.py
   ```
   Open [http://localhost:8080](http://localhost:8080) to use the converter, and [http://localhost:8080/health](http://localhost:8080/health) to check the health endpoint.

---

## How the Harness CI Pipeline Works

Defined in `.harness/ci-cd-pipeline.yaml` (and visible visually in Harness UI):

1. **`build-and-test`** (runs on **every branch push and pull request**):
   - Clones `imchinmayir/unit-converter-cicd` from GitHub.
   - Creates a Python virtual environment, installs `Flask` and `pytest`, and runs `pytest --junitxml=test-results/junit.xml -v`.
   - Uploads `test-results/junit.xml` to Harness CI's **Tests** tab.
2. **`build-and-push`** (runs **only on `main`** when not a PR, and only after `build-and-test` succeeds):
   - Reads Harness Secrets `DOCKERHUB_USERNAME` and `DOCKERHUB_PASSWORD`.
   - Builds the Docker image from `Dockerfile`.
   - Runs a **smoke test** container and verifies `http://127.0.0.1:8080/health` returns `{"status":"ok"}`.
   - Logs in to Docker Hub and pushes `vvce24cseaiml0019/unit-converter-app:latest` and `:<+codebase.commitSha>`.

---

## Checklist of Screenshots for Report

1. GitHub repository (`imchinmayir/unit-converter-cicd`) with pushed files.
2. Harness CI pipeline execution showing both `build-and-test` and `build-and-push` green on `main`.
3. Harness CI `build-and-test` **Tests** tab showing all 13 passing `pytest` cases.
4. Harness Project **Secrets** showing `DOCKERHUB_USERNAME` and `DOCKERHUB_PASSWORD` stored securely.
5. Feature branch Pull Request in GitHub showing Harness CI check passing before merge.
6. Intentionally broken test in a PR showing `build-and-test` failing (and `build-and-push` skipped), followed by fix turning green.
7. GitHub Branch Protection Rule configured for `main` (require PR + Harness CI status check).
8. Harness CI `build-and-push` step logs showing Docker build, `/health` smoke test, and `docker push`.
9. Docker Hub repository showing `vvce24cseaiml0019/unit-converter-app` with `latest` and commit SHA tags.
10. Local `docker pull` & `docker run` in terminal + Unit Converter app running in browser.
