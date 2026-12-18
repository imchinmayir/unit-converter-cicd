# Unit Converter CI/CD Pipeline (Flask + Docker + Travis CI)

A simple Unit Converter web application built with **Python (Flask)**, tested with **pytest**, containerized with **Docker**, and automated with **Travis CI** (`build-and-test` on every branch/PR, `build-and-push` to Docker Hub on `main`).

---

## Project Structure

```text
unit-converter-cicd/
├── .travis.yml           # Travis CI 2-stage pipeline (build-and-test, build-and-push)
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

## How the Travis CI Pipeline Works

Defined in `.travis.yml` using two build stages:

1. **`build-and-test`** (runs on **every branch and pull request**):
   - Installs Python 3.11 dependencies (`Flask` and `pytest`) with pip caching enabled.
   - Runs `pytest --junitxml=test-results/junit.xml -v` and prints all test results in the Travis CI job log.
2. **`build-and-push`** (runs **only on `main`** when `type != pull_request`, and only after `build-and-test` passes):
   - Checks that `DOCKERHUB_USERNAME` and `DOCKERHUB_PASSWORD` environment variables exist.
   - Builds the Docker image from `Dockerfile`.
   - Runs a **smoke test** container and verifies `http://127.0.0.1:8080/health` returns `{"status":"ok"}`.
   - Logs in to Docker Hub and pushes `vvce24cseaiml0019/unit-converter-app:latest` and `:$TRAVIS_COMMIT`.

---

## Checklist of Screenshots for Report

1. GitHub repository (`imchinmayir/unit-converter-cicd`) with pushed files.
2. Travis CI dashboard showing both `build-and-test` and `build-and-push` stages green on `main`.
3. Travis CI `build-and-test` job log showing all 13 passing `pytest` cases.
4. Travis CI Repository Settings -> Environment Variables (`DOCKERHUB_USERNAME` and `DOCKERHUB_PASSWORD` hidden).
5. Feature branch Pull Request in GitHub showing Travis CI check passing before merge.
6. Intentionally broken test in a PR showing Travis CI failing (`build-and-test` red, `build-and-push` skipped), followed by fix turning green.
7. GitHub Branch Protection Rule configured for `main` (require PR + Travis CI check).
8. Travis CI `build-and-push` job log showing Docker build, `/health` smoke test, and `docker push`.
9. Docker Hub repository showing `vvce24cseaiml0019/unit-converter-app` with `latest` and commit SHA tags.
10. Local `docker pull` & `docker run` in terminal + Unit Converter app running in browser.
