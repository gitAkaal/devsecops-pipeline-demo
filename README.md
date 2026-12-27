# DevSecOps pipeline demo

[![Security scan](https://github.com/gitAkaal/devsecops-pipeline-demo/actions/workflows/security-scan.yml/badge.svg)](https://github.com/gitAkaal/devsecops-pipeline-demo/actions/workflows/security-scan.yml)

Two small apps that are vulnerable on purpose, one in Java (Spring Boot) and one in Python (Flask), with GitHub Actions workflows that scan them.

> **Warning:** these apps contain deliberate security holes. Run them only on your own machine or in an isolated lab. Never deploy them.

## Scans

| Workflow | Tool | Type | Runs |
|---|---|---|---|
| `security-scan.yml` | CodeQL (Java, Python) | SAST | Push to main, pull request, weekly, manual |
| `security-scan.yml` | Bandit | SAST (Python) | Same |
| `security-scan.yml` | pip-audit | Python dependencies | Same |
| `semgrep.yml` | Semgrep | SAST | Pull request, push to main, manual. Uses a token when configured |
| `zap-full-scan.yml` | OWASP ZAP | DAST, against both running apps | Manual |

## Pipeline profiles

This repository documents advisory, gated, and split PR/release styles in
[`docs/pipeline-profiles.md`](docs/pipeline-profiles.md). The default workflows
are advisory; `Optional pipeline gate` can demonstrate blocking policy manually.

Findings do not fail the build, because the apps are meant to have them. In a real project you would block on them. CodeQL results go to the Security tab; Bandit, pip-audit, and test reports are uploaded as workflow artifacts.

## What is vulnerable

| App | Examples |
|---|---|
| `python_wordstop/` | SQL injection, command injection, MD5 hashing, missing authorization check, hardcoded secret key, debug endpoint |
| `java_wordstop/` | Command execution, SSRF, unsafe file upload, XML handling, information disclosure, outdated dependencies |

Each app exposes `/health` for container and pipeline monitoring. The health
endpoints report demo availability only and do not replace application security tests.

## Run locally

Python, on port 5000 (it listens on all network interfaces, so use an isolated network):

```bash
cd python_wordstop
pip install -r requirements.txt
python wordstop.py
```

Java, on port 8080 (needs a JDK and Maven):

```bash
cd java_wordstop
mvn spring-boot:run
```

The Python app initializes a local SQLite database automatically.

To keep both demo apps loopback-only:

```bash
docker compose up --build
```

## Tests

Run the Python test suite:

```bash
pytest python_wordstop/test_wordstop.py --junitxml=python-test-results.xml
```

## Safety and findings

Do not expose these apps to untrusted networks. Docker Compose binds the ports to
`127.0.0.1` only, but the applications remain vulnerable by design.

Scanner findings are reported without failing the build. CI also runs the Python
and Java test/build steps; treat failures in those steps as regressions. A hardened
deployment should replace the demo dependencies and vulnerable implementations
rather than suppressing scan results.

## Licence

[MIT](LICENSE)
