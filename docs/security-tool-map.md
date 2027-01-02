# DevSecOps Security Tool Map

This is a curated map of security-control families, where they fit in delivery,
what they are for, and representative open-source and commercial products. It is
not a complete inventory of every vendor or SKU: the market changes constantly,
product names overlap, and feature availability often depends on plan or license.
The examples are not endorsements. Confirm current capabilities, supported
ecosystems, data handling, and pricing with each provider before adoption.

The goal is to select controls for the application's risks, not to install every
scanner. Prefer one well-operated tool per control, then add a second opinion
only where it improves coverage or assurance.

## Placement by control family

| Control family | Where and when to run it | Purpose and useful evidence | Representative products |
|---|---|---|---|
| Threat modeling and design review | Design changes; architecture review; before implementation | Find trust boundaries, abuse cases, and security requirements. Keep threat models, data-flow diagrams, and accepted-risk decisions with the design. | OWASP Threat Dragon; IriusRisk; ThreatModeler |
| Secure coding and SAST | IDE/pre-commit for fast feedback; PR on changed code; scheduled full scan | Find vulnerable code paths and coding errors before merge. Save SARIF or a vendor finding export with source locations and rule IDs. | CodeQL; Semgrep; SonarQube; Checkmarx; OpenText Fortify; Veracode |
| Software composition analysis (SCA) | PR dependency diff; main-branch scan; scheduled refresh | Identify vulnerable, malicious, unsupported, or policy-disallowed packages. Keep dependency alerts, package/version, advisory, fix version, and license decision. | Dependabot; Renovate with OSV-Scanner; Snyk; Mend; Black Duck; FOSSA; JFrog Xray |
| Dependency and license review | PR when manifests or lockfiles change; release review | Evaluate newly introduced components, transitive risk, and license obligations before adoption. Keep the dependency diff, severity decision, and exception rationale. | GitHub Dependency Review; FOSSA; Snyk; Mend; Black Duck; JFrog Xray |
| Secret detection | Editor/pre-commit; push protection; PR and repository history scans | Prevent credentials from entering source control and locate historical leaks. Keep redacted findings and rotation/containment status; immediately revoke exposed credentials. | GitHub Secret Scanning and push protection; Gitleaks; TruffleHog; GitGuardian |
| Secrets management | Runtime deployment and job identity setup, not source code | Issue short-lived credentials to workloads and CI jobs; avoid storing long-lived cloud keys in repositories or workflow files. Keep identity bindings and access audit trails. | HashiCorp Vault; AWS Secrets Manager; Azure Key Vault; Google Secret Manager; 1Password Secrets Automation |
| API contract and security testing | API schema changes in PR; authenticated test environment before release | Check schema consistency, authorization expectations, input validation, and common API risks. Keep OpenAPI/GraphQL specs, contract results, and scoped test reports. | Schemathesis; OWASP ZAP API Scan; 42Crunch; StackHawk; Salt Security |
| DAST and web application testing | Ephemeral test app on PR for passive checks; isolated staging before release for active checks | Test the running application through HTTP rather than only inspecting source. Keep HTML/JSON findings, target/version, scan configuration, and triage state. | OWASP ZAP; Burp Suite Enterprise; Invicti; Acunetix; HCL AppScan; StackHawk |
| IAST and RASP | Instrumented QA/staging tests; runtime protection for selected applications | Observe vulnerable code paths while requests execute, or detect/block selected attacks at runtime. Keep runtime findings and the corresponding build/test context. | Contrast Assess/Protect; HCL AppScan; Seeker |
| Fuzz and property testing | Unit/integration CI for bounded runs; longer scheduled campaigns | Explore malformed and unexpected inputs that example-based tests miss. Keep crash inputs, minimized reproductions, coverage, and regression tests. | AFL++; libFuzzer; Jazzer; OSS-Fuzz; Hypothesis |
| Infrastructure-as-code and configuration scanning | PR for Terraform, CloudFormation, Kubernetes, Helm, Dockerfiles, and CI policy; plan review before apply | Catch public exposure, weak identity, unsafe defaults, and policy violations before provisioning. Keep plan/config results and policy decision. | Checkov; Trivy config; KICS; Snyk IaC; Wiz; Prisma Cloud |
| Container and virtual-machine image scanning | After image build and before registry promotion; rescan images on a schedule | Find vulnerable OS and application packages, risky image configuration, and unsupported base images. Keep image digest, SBOM, scanner report, and remediation owner. | Trivy; Grype; Clair; Anchore; Docker Scout; Aqua; Sysdig |
| SBOM, VEX, and component inventory | Build each release candidate; refresh when dependency inputs change | Record included components and communicate whether known vulnerabilities affect the shipped product. Retain SPDX or CycloneDX SBOMs and VEX statements with the artifact. | Syft; CycloneDX CLI; SPDX tools; Dependency-Track; Anchore; commercial SCA suites |
| Artifact signing and build provenance | Build once; attest and sign before promotion; verify at deploy | Bind an artifact digest to its source, workflow, builder, and test evidence. Keep signatures, attestations, verification results, and immutable digests. | Sigstore Cosign; GitHub artifact attestations; in-toto; SLSA-compatible builders |
| Kubernetes and admission policy | Rendered manifests in PR; cluster admission at deploy; periodic cluster review | Find unsafe workload settings and enforce policy when resources enter a cluster. Keep rendered manifests, policy results, and admission decisions. | Kubescape; kube-bench; kube-linter; Kyverno; OPA Gatekeeper; Prisma Cloud; Sysdig |
| Cloud posture, identity, and entitlement | IaC plan before apply; continuous cloud-account scans after deploy | Detect risky IAM grants, exposed services, and cloud misconfiguration. Use federated CI identity such as OIDC instead of static cloud keys. Keep posture findings, cloud resource IDs, and remediation status. | Prowler; ScoutSuite; AWS Security Hub; Microsoft Defender for Cloud; Google Security Command Center; Wiz; Orca; Prisma Cloud |
| Endpoint, host, and workload runtime protection | After deployment and continuously on hosts, containers, and workloads | Detect suspicious behavior and protect running systems. These controls are operational sensors, not substitutes for CI checks. Keep alert events, host/workload identity, and incident links. | Falco; Tetragon; Wazuh; CrowdStrike Falcon; Microsoft Defender for Endpoint; SentinelOne |
| Vulnerability management and remediation | Aggregate findings continuously; prioritize by exploitability and exposure; track to closure | Deduplicate results from scanners, assign owners and due dates, and measure remediation. Keep finding provenance, risk decision, SLA, exception expiry, and closure evidence. | DefectDojo; Tenable; Qualys; Rapid7; Vulcan; GitHub Security Overview |
| SIEM and SOAR | Ingest runtime, cloud, identity, and CI signals continuously | Correlate alerts, investigate incidents, and automate approved response actions. Keep normalized events, investigation timeline, and response audit trail. | Splunk; Microsoft Sentinel; Elastic Security; Google SecOps; IBM QRadar |
| Compliance and policy evidence | Policy checks in PR/build/deploy; evidence collection at release and continuously | Map technical controls to obligations without treating a scanner pass as proof of compliance. Keep control mappings, policy decisions, SBOMs, attestations, approvals, and time-bounded exceptions. | OPA/Conftest; Chef InSpec; OpenSCAP; AWS Config; Drata; Vanta |
| Mobile application security | Mobile source/build checks in PR; test packaged apps before store release | Review mobile code, package configuration, embedded secrets, and platform-specific behavior. Keep the app package digest, scan report, and tested platform/version. | MobSF; NowSecure; AppSweep; Guardsquare; Checkmarx |
| Data security and DLP | Data flows and schemas at design/release; continuous monitoring in data platforms | Find sensitive data exposure, risky flows, and policy violations; this is usually a data-platform control rather than a build step. Keep classification, policy findings, and approved flow records. | Microsoft Purview; Google Cloud DLP; Nightfall; BigID; Securiti |

Tool capabilities can span several rows. For example, a cloud security platform
may include IaC checks, posture management, container scanning, and runtime
visibility; decide which specific control it owns to avoid duplicate alerts and
unclear remediation responsibility.

## Suggested pipeline sequence

| Delivery point | Typical controls | Decision and evidence |
|---|---|---|
| Plan and design | Threat model, data classification, security requirements | Threat model and reviewed risks |
| Developer workstation | IDE SAST, secret checks, unit tests | Fast local feedback and safe test fixtures |
| Pull request | Tests, SAST, dependency review, secret scan, IaC checks, policy-as-code | Block selected new/high-risk issues; attach reports or SARIF |
| Main-branch build | Full SAST/SCA, container build, SBOM, image scan | Immutable build record, findings, and component inventory |
| Test environment | API contract checks, DAST, fuzz, IAST | Test reports tied to the exact build digest |
| Release promotion | Vulnerability policy, license decision, signing, provenance verification, approval | Signed artifact, SBOM/VEX, provenance, approvals |
| Deployment | IaC plan review, image signature check, Kubernetes admission policy | Deployment decision and policy evidence |
| Runtime operations | CSPM/CNAPP, EDR/eBPF, SIEM/SOAR, vulnerability remediation | Alerts, incidents, ownership, remediation SLA |

Not every control belongs in every stage. Keep fast and high-signal checks close
to the developer; use scheduled scans and runtime monitoring for broad or
environment-dependent coverage. Run active security tests only against systems
you own and have explicitly scoped.

## Artifacts to keep

- **Finding reports:** SARIF where supported, otherwise JSON/HTML or vendor
  exports; record tool/version, commit or image digest, scan scope, and timestamp.
- **Test evidence:** JUnit/Surefire output, API/DAST reports, fuzz crash inputs,
  and regression tests for fixed issues.
- **Supply-chain evidence:** SPDX or CycloneDX SBOM, VEX where applicable,
  checksums, signatures, and build provenance/attestations.
- **Policy evidence:** policy bundle/version, pass/fail decision, approval, and
  exceptions with owner, reason, and expiry.
- **Operational evidence:** finding owner, severity rationale, exploitability or
  exposure context, remediation SLA, incident link, and closure evidence.

Keep artifacts access-controlled and redact secret values. Reports can contain
source excerpts, endpoint details, internal hostnames, or package metadata.
Upload evidence for review; do not mistake artifact retention for remediation.

## Choosing and operating tools

1. Start with the application's language, deployment model, data sensitivity,
   threat model, and regulatory obligations.
2. Select the control families that address those risks, then verify the tool's
   ecosystem coverage and operating model.
3. Begin in report-only mode, establish a reviewed baseline, and make selected
   new or severe findings blocking. Do not silently suppress existing findings.
4. Assign an owner and expiry to exceptions; route findings to the team that can
   fix them and measure remediation time.
5. Keep workflow permissions minimal, avoid long-lived cloud credentials, and
   pin third-party Actions to reviewed commit SHAs.
6. Reassess coverage and licensing periodically; do not assume that one vendor
   product covers every control named in its marketing materials.

## References

- [OWASP DevSecOps Guideline](https://owasp.org/www-project-devsecops-guideline/latest/)
- [OWASP CI/CD Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html)
- [NIST Secure Software Development Framework (SP 800-218)](https://csrc.nist.gov/pubs/sp/800/218/final)
- [SLSA build levels](https://slsa.dev/spec/v1.1/levels)
- [GitHub security features and plan availability](https://docs.github.com/en/code-security/getting-started/github-security-features)
- [Secure use of GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use)
