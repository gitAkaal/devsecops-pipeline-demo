# DevSecOps Pipeline Patterns

[![Security scan](https://github.com/gitAkaal/devsecops-pipeline-demo/actions/workflows/security-scan.yml/badge.svg)](https://github.com/gitAkaal/devsecops-pipeline-demo/actions/workflows/security-scan.yml)

**See how security checks fit into a software pipeline, from the first code change to release.**

Two small apps, one in Java and one in Python, contain security holes on purpose. Six example pipelines
test, scan and package them, so you can see what each kind of check does and what evidence it leaves.

| If you are | Start with |
|---|---|
| New to the topic, or a manager deciding which checks to fund | [The website](https://gitakaal.github.io/devsecops-pipeline-demo/) |
| A security lead comparing tools | [The security-tool map](docs/security-tool-map.md): 22 families of controls, from planning to runtime |
| An engineer building a pipeline | [The pipeline guide](docs/pipeline-profiles.md) and the six patterns below |
| Anyone who prefers a picture | [Data flow diagrams](docs/data-flow.md): from a code change to evidence, and inside the two apps |
| Learning or teaching | [What is vulnerable](#what-is-vulnerable), then [Run locally](#run-locally) |

> **Warning:** these apps contain deliberate security holes. Run them only on your own machine or in an isolated lab. Never deploy them.

## The six pipeline patterns

| Pattern | Workflow | Trigger | Example evidence |
|---|---|---|---|
| PR fast feedback | [`pr-validation.yml`](.github/workflows/pr-validation.yml) | Pull request | Python and Java test reports |
| Continuous integration | [`ci-build.yml`](.github/workflows/ci-build.yml) | Main push, manual | App packages, checksums, tests |
| Continuous security | [`security-scan.yml`](.github/workflows/security-scan.yml), [`semgrep.yml`](.github/workflows/semgrep.yml) | PR, main, weekly, manual | CodeQL, Semgrep, Bandit, dependency findings |
| Container supply chain | [`container-supply-chain.yml`](.github/workflows/container-supply-chain.yml) | PR, main, manual | Image SBOMs and Trivy reports |
| Dynamic security testing | [`zap-full-scan.yml`](.github/workflows/zap-full-scan.yml) | Manual | ZAP reports for both apps |
| Release promotion simulation | [`release-simulation.yml`](.github/workflows/release-simulation.yml) | Manual | Checksummed candidate and provenance |

The scan examples are advisory because expected vulnerabilities are part of the
lab. [`pipeline-gate.yml`](.github/workflows/pipeline-gate.yml) separately
demonstrates advisory versus blocking policy. For full workflow details,
artifacts, and safety guidance, see the [pipeline guide](docs/pipeline-profiles.md).
For tool placement, purpose, representative open-source/commercial options, and
recommended evidence, see the [security-tool map](docs/security-tool-map.md) or
[open the hosted site](https://gitakaal.github.io/devsecops-pipeline-demo/).

The market changes too quickly for a complete vendor inventory. The map is a
curated set of major tool families and examples, not an endorsement or a claim
that every listed product is configured in this repository. It also distinguishes
pipeline checks from controls that belong in cloud and runtime operations.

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

Run the Java test suite:

```bash
cd java_wordstop
mvn test
```

## Website

The static website is published from `site/` to GitHub Pages by
[`pages.yml`](.github/workflows/pages.yml) whenever the site or its guide changes
on `main`. For first-time setup, a repository administrator must set **Settings
→ Pages → Build and deployment → Source** to **GitHub Actions**; the workflow
cannot enable Pages for a repository.

## Safety and findings

Do not expose these apps to untrusted networks. Docker Compose binds the ports to
`127.0.0.1` only, but the applications remain vulnerable by design.

Scanner findings are reported without failing the build. CI also runs the Python
and Java test/build steps; treat failures in those steps as regressions. A hardened
deployment should replace the demo dependencies and vulnerable implementations
rather than suppressing scan results.

## Help and contributing

Questions and ideas are welcome in the [issues](https://github.com/gitAkaal/devsecops-pipeline-demo/issues).
See [CONTRIBUTING.md](CONTRIBUTING.md) to propose a change, and [SECURITY.md](SECURITY.md) to report a
problem privately.

## Licence

[MIT](LICENSE)
