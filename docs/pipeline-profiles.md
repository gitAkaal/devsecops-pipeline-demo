# DevSecOps Pipeline Profiles

This repository demonstrates two distinct pipeline styles. The application is
deliberately vulnerable, so a profile that blocks a scan finding is not intended
to be enabled against the demo branch without a reviewed policy baseline.

## 1. Advisory pipeline

The default GitHub Actions model is advisory:

- CodeQL, Bandit, pip-audit, Semgrep, and ZAP produce findings.
- Tests and builds must pass.
- Scan findings are reported but do not block the workflow.
- Reports are uploaded as workflow artifacts or appear in GitHub Security.

Use this profile for a learning repository, legacy inventory, or an early
security baseline.

## 2. Gated pipeline

The optional `Optional pipeline gate` workflow demonstrates an enforcement
model. It can run in advisory or blocking mode:

- **advisory**: scans report findings without failing.
- **blocking**: Bandit, pip-audit, tests, and Maven build failures stop the job.

Use blocking mode for a protected production branch or release, after defining
an approved exception policy.

## 3. Split PR and release pipeline

A production rollout should usually split work by risk:

1. Pull requests run unit tests and fast SAST checks.
2. Protected merges run dependency and full-build checks.
3. Releases run DAST, container analysis, and policy enforcement.

This repository already separates fast checks, the manual ZAP workflow, and
optional blocking gates. This keeps CI feedback fast without hiding deep tests.

## Evidence retained

| Artifact | Purpose |
|---|---|
| `python-test-results.xml` | Python JUnit test evidence |
| `java-test-results/*` | Java Surefire test evidence |
| `bandit-report.json` | Python SAST findings |
| `pip-audit-report.json` | Python dependency findings |
| ZAP reports | Java and Python DAST evidence |

## Suggested policy progression

1. Inventory findings and accept or remove existing debt.
2. Pin and cache tool/dependency versions.
3. Convert only selected findings into blocking policy rules.
4. Add ownership and documented exceptions for new findings.
5. Require security checks before production deployment.
