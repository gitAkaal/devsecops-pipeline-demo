# DevSecOps Pipeline Patterns

This repository is a learning lab for comparing pipeline architectures. It is
not a production application: both sample apps intentionally contain security
vulnerabilities. The workflows report the expected scan findings; they do not
deploy these apps to an internet-facing environment.

There is no single industry-prescribed number of pipeline types. This repository
uses six patterns because each demonstrates a different trigger, decision point,
or security boundary without multiplying near-identical scanner workflows.

## Pipeline catalog

| Pattern | Workflow | Trigger | Main decision | Evidence |
|---|---|---|---|---|
| Pull-request fast feedback | [`pr-validation.yml`](../.github/workflows/pr-validation.yml) | Pull request to `main` | Tests must pass before merge | Python JUnit XML and Java Surefire reports |
| Continuous integration build | [`ci-build.yml`](../.github/workflows/ci-build.yml) | Push to `main`, manual | Test and package a commit | Java JAR, Python source bundle, checksums, test reports |
| Continuous security | [`security-scan.yml`](../.github/workflows/security-scan.yml), [`semgrep.yml`](../.github/workflows/semgrep.yml) | PR, main, weekly, manual | Review SAST and dependency findings | CodeQL Security tab, Semgrep/Bandit/pip-audit JSON |
| Container supply chain | [`container-supply-chain.yml`](../.github/workflows/container-supply-chain.yml) | PR, main, manual | Inspect images without publishing them | SPDX SBOMs and Trivy JSON |
| Dynamic application security | [`zap-full-scan.yml`](../.github/workflows/zap-full-scan.yml) | Manual | Test running apps in an ephemeral CI runner | ZAP reports for each app |
| Release promotion simulation | [`release-simulation.yml`](../.github/workflows/release-simulation.yml) | Manual with target selection | Verify checksums and provenance before simulated promotion | Candidate archive, SHA256SUMS, build provenance |

The weekly security scan is the continuous-security pattern's maintenance
trigger, not an extra pipeline architecture. [`pipeline-gate.yml`](../.github/workflows/pipeline-gate.yml)
is an optional policy demonstration: choose advisory mode to report findings or
blocking mode to fail on configured findings.

## Why these six

- **Fast feedback** shows isolated, parallel PR checks and test evidence.
- **Continuous integration** demonstrates repeatable build and packaging on the
  protected branch.
- **Continuous security** demonstrates source and dependency analysis on code
  changes plus scheduled re-checks.
- **Container supply chain** adds image inspection, component inventories, and
  vulnerability evidence without pushing images to a registry.
- **DAST** demonstrates scanning a running app rather than only reading source.
- **Release simulation** demonstrates artifact identity, checksums, provenance,
  and environment approval boundaries without deploying vulnerable software.

This separation reflects common guidance rather than a universal count:
[DORA delivery capabilities](https://dora.dev/capabilities/),
[NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final), and
[SLSA build levels](https://slsa.dev/spec/v1.1/levels) describe practices and
assurance goals that span these patterns.

## Running and comparing the examples

1. Open the **Actions** tab and select the workflow.
2. Use **Run workflow** for manual workflows; PR and main-branch examples run
   from their configured Git events.
3. Compare triggers, permissions, blocking behavior, duration, and uploaded
   evidence rather than comparing tools alone.
4. Download the run artifacts to inspect test results, SBOMs, scans, or release
   evidence.

To make the promotion simulation require human approval, create GitHub
Environments named `staging-simulation` and `production-simulation` and add
required reviewers in repository settings. Without those environment rules the
workflow only demonstrates artifact verification; it still performs no deploy.

To publish the guide, a repository administrator must enable GitHub Pages and
select **GitHub Actions** as the build source under **Settings → Pages**. The
Pages workflow deploys `site/` after that one-time repository setup.

## Safety and policy

The Python and Java apps are deliberately vulnerable and their credentials and
findings are lab examples. Use the local loopback-only Compose setup, never give
these jobs production credentials, and do not deploy either app. The container
workflow builds locally and intentionally does not publish images. Release
promotion verifies a packaged candidate and then stops.

Default scan workflows are advisory because existing findings are expected.
For a real application, establish a reviewed baseline, define exceptions with
owners and expiry, then make selected new or severe findings blocking. Keep
workflow permissions minimal and do not check out untrusted pull request code
inside privileged `pull_request_target` or `workflow_run` jobs. See
[GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use).
