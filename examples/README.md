# Examples

Four full inputs and outputs, one for each kind of job. The screenshots are fictional screens
drawn for this project (`tools/make_eval_fixtures.py`), not real products. Each `report.md` is
what an agent wrote with the skill, unedited, for the request in the second column.

| Example | The request | What it shows |
|---|---|---|
| [`pricing-card-cramped/`](pricing-card-cramped/) | "it feels kind of cheap and cramped but i can't put my finger on why" | Several findings, each a comparison of two gaps, with fix values and a checked final ladder |
| [`signup-card-good/`](signup-card-good/) | "quick sanity check on the spacing and grouping, is anything wrong?" | A good design ends in "No serious violations" and says what works. The skill does not invent problems |
| [`settings-screen-2x/`](settings-screen-2x/) | "give me numbers i can hand to the dev" | A 2x phone screenshot: the scale is found first and every number is in pt |
| [`header-a-vs-b/`](header-a-vs-b/) | "which one has better spacing and grouping, and why?" | Two variants compared; the verdict is backed by gap numbers for both |

The reports are agent output, so wording changes from run to run. Read them as samples, not as a
fixed format: the format is defined in [`SKILL.md`](../skills/spacing-ladder/SKILL.md).
