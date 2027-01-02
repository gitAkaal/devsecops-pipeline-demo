# Security policy

## The holes in the demo apps are deliberate

The apps in `python_wordstop/` and `java_wordstop/` are vulnerable on purpose, so please don't report
those holes. The [README](README.md#what-is-vulnerable) lists examples.

Run the apps only on your own machine or in an isolated lab. Never deploy them.

## What to report

- A workflow that a stranger could use to run code with write access, or to read a secret
- A real password, key or token committed by mistake
- A way for the apps to reach other machines when started with `docker compose`

## How to report

Use [GitHub private reporting](https://github.com/gitAkaal/devsecops-pipeline-demo/security/advisories/new).
Please do not open a public issue for these. Include the file, the steps and what an attacker would gain.

Only the `main` branch gets fixes.
