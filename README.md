# Unit Converter CI/CD Pipeline (Flask + Docker + CircleCI)

A simple Unit Converter web application built with **Python (Flask)**, tested with **pytest**, containerized with **Docker**, and automated with **CircleCI** (`build-and-test` on every branch/PR, `build-and-push` to Docker Hub on `main`).

---

## Project Structure

```text
unit-converter-cicd/
├── .circleci/
│   └── config.yml        # CircleCI workflow (build-and-test, build-and-push)
├── templates/
│   └── index.html        # Clean web UI (Celsius/Fahrenheit, km/miles)
├── tests/
│   └── test_converter.py # 13 automated unit & endpoint tests (pytest)
├── app.py                # Flask web server + /health endpoint (port 8080)
├── converter.py          # Pure conversion functions for easy unit testing
├── Dockerfile            # Container image running the app on port 8080
├── pytest.ini            # Pytest configuration (sets pythonpath)
├── requirements.txt      # Flask and pytest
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

## How the CircleCI Pipeline Works

Defined in `.circleci/config.yml` under workflow `ci-cd-pipeline`:

1. **`build-and-test`** (runs on **every branch and pull request**):
   - Checks out code from GitHub (`imchinmayir/unit-converter-cicd`).
   - Restores/saves pip virtual environment cache using `requirements.txt`.
   - Runs `pytest --junitxml=test-results/junit.xml -v`.
   - Uploads results via `store_test_results` so CircleCI displays pass/fail details in the **Tests** tab.
2. **`build-and-push`** (runs **only on `main`** after `build-and-test` passes):
   - Verifies `DOCKERHUB_USERNAME` and `DOCKERHUB_PASSWORD` environment variables exist.
   - Starts `setup_remote_docker` and builds the Docker image.
   - Runs a **smoke test** container and checks `/health` returns `{"status":"ok"}`.
   - Logs in to Docker Hub and pushes `vvce24cseaiml0019/unit-converter-app:latest` and `:$CIRCLE_SHA1`.

---

## Checklist of Screenshots for Report

1. GitHub repository (`imchinmayir/unit-converter-cicd`) with pushed files.
2. CircleCI `ci-cd-pipeline` workflow showing both `build-and-test` and `build-and-push` green on `main`.
3. CircleCI `build-and-test` **Tests** tab showing all 13 passing tests.
4. CircleCI Project Settings -> Environment Variables (`DOCKERHUB_USERNAME` and `DOCKERHUB_PASSWORD` masked).
5. Feature branch Pull Request in GitHub showing CircleCI check passing before merge.
6. Intentionally broken test in a PR showing CircleCI failing (`build-and-test` red, `build-and-push` skipped), followed by fix turning green.
7. GitHub Branch Protection Rule configured for `main` (require PR + CircleCI status check).
8. CircleCI `build-and-push` **Steps** tab showing Docker build, smoke test, and push.
9. Docker Hub repository showing `vvce24cseaiml0019/unit-converter-app` with `latest` and commit SHA tags.
10. Local `docker pull` & `docker run` in terminal + Unit Converter app running in browser.
