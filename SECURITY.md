# Security

## What the skill runs

The skill is instructions, one reference file and images. It has no scripts, runs no commands,
uses no network and asks the agent to do none of those. It tells the agent to judge the
screenshot that the user gives it, and to read its own `references/examples.md` and the images in
`assets/examples/` when it needs them.

The repository has two development tools, `tools/render_examples.py` and
`tools/make_eval_fixtures.py`. They are not part of the installed skill. They write PNG files
into this repository, use only the Python standard library, and start a local Chrome only.
`scripts/validate.sh` reads files and prints results.

## Reporting a problem

If you find a security problem (for example, wording that can make an agent do something
unsafe), use [private vulnerability reporting](https://github.com/Free-cat/spacing-ladder/security/advisories/new)
and do not open a public issue. For other defects, open a normal issue.

Do not attach confidential screenshots to public issues.
