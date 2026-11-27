# Evals

Four cases that check the skill on fresh, unannotated screenshots. They are **not** the reference
images that the skill itself ships (the skill may open those, so testing on them would be
contaminated). The layout is the one `claude plugin eval` reads: one folder per case with
`prompt.md`, `case.yaml`, `graders/` (one statement per file) and `files/` (the inputs).

| Case | Input | What it checks | Assertions |
|---|---|---|---|
| `flags-cramped-pricing-card` | `pricing-card.png` | A pricing card with planted faults: padding 10, check icons 34 from labels while rows are 6 apart, the button 8 below the list | 7 |
| `keeps-quiet-on-good-signup-card` | `signup-card.png` | A well-made signup card. The skill must end in "no serious violations" and must not invent problems | 5 |
| `reads-2x-mobile-settings-screen` | `settings-mobile.png` | A 2x phone screenshot (780 px wide, 390 pt screen). The skill must find the scale first and give numbers in pt | 6 |
| `compares-two-header-variants` | `header-a.png, header-b.png` | Two headers: A has every gap about 28, B has three groups. The skill must pick B and back it with numbers | 6 |

The screenshots are rendered by [`tools/make_eval_fixtures.py`](../tools/make_eval_fixtures.py);
the planted values are listed at the top of that file, so every claim of a report can be checked
against ground truth.

## Run them

With Claude Code 2.1.269 or later, from the repository root (this runs real, billed model calls,
each case with and without the skill):

```bash
claude plugin eval . --allow-tools Write,Edit,Bash --scaffold
```

Without the CLI, or to use your own agent: for each case, give an agent the prompt from
`prompt.md` and the files from `files/`, once with the skill and once without, save its
`spacing-review.md`, and check every statement in `graders/` against it. Judge a statement only
from the report: if the report does not say it, it fails.

## Results

Version 0.1.0, one run per cell, passed assertions. The "with the skill" column is from the
final wording of the skill (2026-11-27). The "without the skill" column is from 2026-11-26 for the
first three cases and 2026-11-27 for the header case; the screenshots did not change between those
runs.

| Case | Without the skill | With the skill |
|---|---|---|
| `flags-cramped-pricing-card` | 4 of 7 | 7 of 7 |
| `keeps-quiet-on-good-signup-card` | 5 of 5 | 5 of 5 |
| `reads-2x-mobile-settings-screen` | 5 of 6 | 6 of 6 |
| `compares-two-header-variants` | 5 of 6 | 6 of 6 |
| **Total** | **19 of 24** | **24 of 24** |

What the numbers do and do not say:
- One run per cell, four cases, and the grading was done by the author of the skill, not by an
  independent grader. A difference of one or two assertions is not a result.
- Without the skill the model already finds the large faults and stays quiet on a good design.
  Where the skill helps is the discipline: it states the scale, compares two gaps for every
  finding, checks that the proposed values form an ordered ladder, and keeps a fixed report.
  Most misses without the skill are in those items, not in what the model sees.
- Cost, summed over three of the cases: about 311k tokens and 98 s without the skill, about 332k
  tokens and 131 s with it (measured on an earlier wording of the skill).
- Tested with one model family. Smaller and larger models were not run.

## Real sites

Besides these cases, the skill was run on screenshots of six public sites next to the same
model without the skill. Third-party screenshots are not committed. On a login page, the eight
gaps that the skill reported were checked against the pixels of the screenshot and all were
within 1-2 px; the run without the skill had two wrong gaps (it measured from the start of one
row to the start of the next, not the clear space). The first wording over-reported on
well-made pages (four "violations" at 1.3-1.4x on a good login form), so the severity rule was
tightened: a pair in the right order that is only 1.2-1.5x apart is now a minor note. A phone-page
capture was cropped on the right and does not count.

## Not done yet

- **Trigger evals.** Whether the skill description makes agents pick the skill for the right
  requests (and not for code-level UX audits, contrast checks or copy review) has not been
  measured. The attempt was inconclusive: the queries referred to attachments that did not
  exist, and other skills on the machine competed for the same requests.
- Independent grading, several runs per cell, and runs on other models.
