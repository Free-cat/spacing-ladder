# Contributing

Useful contributions: a screenshot type where the review is wrong or misses something (use the
"review is wrong" issue template), a better trigger phrase for the skill description, a clearer
example, an install fix for an agent that is not tested yet (Cursor, Gemini CLI).

## Before you open a pull request

1. Run `bash scripts/validate.sh`. It must print `ALL CHECKS PASSED`. It checks that the
   manifests agree, the skill follows the Agent Skills limits, links resolve and the text is
   English.
2. If you change `skills/spacing-ladder/SKILL.md`, run the eval cases ([`evals/README.md`](evals/README.md))
   with and without your change. The case `keeps-quiet-on-good-signup-card` guards the most
   important rule: a good design must end in "no serious violations". A change that makes it
   invent problems is a regression, even if it improves another case.
3. If you change a number in a reference example, change it in `tools/render_examples.py`, run
   `python3 tools/render_examples.py`, and update `skills/spacing-ladder/references/examples.md`.
4. Keep the skill short. `SKILL.md` stays under 500 lines; detail goes in `references/`.
5. Keep the text in English and in your own words.

## Design decisions to keep

- The skill judges by eye. Do not add a script that measures pixels: vision compares "this is
  bigger than that" well and absolute pixels poorly, and the report is built on comparisons.
- A finding is a comparison of two gaps. A pair in the right order that is only 1.2-1.5x apart
  is a minor note, not a violation.
- The reference examples are read on demand, not before every review (measured: extra cost,
  no measurable quality).

## Checking on real sites

Capture a public page with headless Chrome (`--window-size`, `--force-device-scale-factor`), run
the skill and the same model without it, and compare the gaps the report names with the pixels
of the screenshot. Do not commit screenshots of third-party sites. Headless Chrome does not
make a window narrower than about 500 px, so a phone width needs real device emulation.
