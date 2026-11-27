## What changed and why

## Checks
- [ ] `bash scripts/validate.sh` prints `ALL CHECKS PASSED`
- [ ] If `SKILL.md` changed: the eval cases in `evals/` were run with and without the change, and the "good design" case still ends in "no serious violations"
- [ ] If a number in an example changed: it is changed in `tools/render_examples.py` and `references/examples.md`, and the images are re-rendered
- [ ] The text is in English, in your own words
