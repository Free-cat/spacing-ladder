# Changelog

All notable changes are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/),
and the project follows [Semantic Versioning](https://semver.org/).

## 0.1.0 - 2026-11-27

First public version.

### Added
- The skill `spacing-ladder`: a visual review of UI screenshots by the spacing ladder (related
  is closer than unrelated; gaps grow from the inside out). It reviews one screenshot or compares
  two, finds the scale first, states each finding as a comparison of two gaps, and ends with a
  final ladder of values that you can check for order.
- Padding step of the ladder is scoped to contained components (cards, panels, fields, buttons); a full-width bar may space its groups wider than its side padding.
- Severity rule: a pair of gaps in the right order that is only 1.2-1.5x apart is a minor note,
  not a violation; padding equal to a gap between groups is allowed.
- Six measured BAD/GOOD reference images and a walkthrough (`references/examples.md`), rendered by
  `tools/render_examples.py`. They are read on demand.
- Install paths: `npx skills add`, Claude Code marketplace, Codex marketplace (all three checked
  from GitHub); manifests for Cursor and Gemini CLI (not tested in the apps).
- Four eval cases on fresh screenshots in the layout that `claude plugin eval` reads, with
  fixtures rendered by `tools/make_eval_fixtures.py`; `evals/README.md` explains how to run them.
- An explainer video for the README (`docs/media/`).
- `scripts/validate.sh` (manifests agree, Agent Skills limits, links, English only, no local paths)
  and a CI workflow that runs it. Issue and pull request templates.
