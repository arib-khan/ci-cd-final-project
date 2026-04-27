# ci-cd-final-project

A lightweight RESTful microservice for creating and tracking named counters. Built to demonstrate a full CI/CD pipeline using GitHub Actions for continuous integration and OpenShift Pipelines (Tekton) for continuous deployment.

## Project Name

ci-cd-final-project

## What it does

This service lets you create, read, increment, and delete named counters through a simple REST API. It's designed as a backend microservice that can be paired with any frontend UI.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Service info |
| GET | `/health` | Health check |
| GET | `/counters` | List all counters |
| POST | `/counters/<name>` | Create a new counter |
| GET | `/counters/<name>` | Read a counter |
| PUT | `/counters/<name>` | Increment a counter |
| DELETE | `/counters/<name>` | Delete a counter |

## CI/CD Overview

### GitHub Actions (CI)
Triggers automatically on every push or pull request to `main`:
- Installs dependencies
- Lints code with **flake8**
- Runs unit tests with **nosetests**

### OpenShift Pipelines / Tekton (CD)
Full deployment pipeline with these steps in order:
1. `cleanup` — wipes the workspace
2. `git-clone` — pulls latest code
3. `flake8` — linting
4. `nose` — unit tests
5. `buildah` — builds the container image
6. `openshift-client` — deploys to the cluster

## Local Setup

```bash
git clone https://github.com/{your_github_account}/ci-cd-final-project.git
cd ci-cd-final-project
bash bin/setup.sh
exit
```

Open a new terminal, then verify:

```bash
which python      # should point to the venv
python --version  # should be Python 3.8.x
```

## Run Tests Locally

```bash
nosetests -v --with-spec --spec-color --with-coverage --cover-package=app
```

## Lint Locally

```bash
flake8 service --count --select=E9,F63,F7,F82 --show-source --statistics
flake8 service --count --max-complexity=10 --max-line-length=127 --statistics
```

## Project Structure

```
ci-cd-final-project/
├── .github/
│   └── workflows/
│       └── workflow.yml        # GitHub Actions CI pipeline
├── .tekton/
│   └── tasks.yml               # Tekton cleanup + nose tasks
├── service/
│   ├── __init__.py             # Flask app init
│   ├── routes.py               # All API route handlers
│   └── common/
│       ├── status.py           # HTTP status code constants
│       ├── error_handlers.py   # Flask error handlers
│       └── log_handlers.py     # Logging setup
├── tests/
│   └── test_routes.py          # Full unit test suite
├── bin/
│   └── setup.sh                # Dev environment setup script
├── Dockerfile                  # Container image definition
├── requirements.txt
├── setup.cfg
└── README.md
```

## License

Apache License 2.0 — see [LICENSE](LICENSE)
