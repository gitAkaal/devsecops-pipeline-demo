# Contributing

Corrections, clearer explanations and new pipeline examples are welcome.

## Before you start

- For a small fix, open a pull request.
- For a new pipeline pattern or tool, open an issue first and say what it would teach.
- Please don't fix the security holes in the demo apps. They are there for the scanners to find.

## Check your change

```bash
pip install -r python_wordstop/requirements.txt
pytest python_wordstop/test_wordstop.py
cd java_wordstop && mvn test
```

## Rules for workflows

- Pin every action to a full commit SHA, with the version in a comment.
- Give each workflow only the permissions it needs.
- Never use a real secret. All data in this repository is made up.

By contributing, you agree that your work is shared under the [MIT licence](LICENSE), and you accept the
[code of conduct](CODE_OF_CONDUCT.md). Report security problems as described in [SECURITY.md](SECURITY.md).
