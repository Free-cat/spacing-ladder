<h1 align="center">Spacing Ladder</h1>

<p align="center">
  An agent skill that tells you why a screen looks cramped, cluttered or cheap,<br>
  and gives you the numbers to fix it.
</p>

<p align="center">
  <a href="https://github.com/Free-cat/spacing-ladder/releases/download/v0.1.0/spacing-ladder-explainer.mp4"><img src="docs/media/spacing-ladder-explainer.gif" alt="A cramped product card is dropped into spacing-ladder. The skill compares pairs of gaps, points at what stuck to what, and the gaps are dragged from BAD to GOOD with the numbers rolling live." width="720"></a>
</p>

<p align="center">
  <a href="https://github.com/Free-cat/spacing-ladder/releases/download/v0.1.0/spacing-ladder-explainer.mp4">Watch with sound (MP4)</a>
</p>

<p align="center">
  <a href="https://github.com/Free-cat/spacing-ladder/actions/workflows/validate.yml"><img src="https://github.com/Free-cat/spacing-ladder/actions/workflows/validate.yml/badge.svg" alt="validate"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License: MIT"></a>
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/format-Agent%20Skills-black.svg" alt="Agent Skills"></a>
</p>

You give an agent a screenshot of a website, app screen, dashboard, card, form, header or email,
and ask what is wrong. Most of the time the answer is spacing: the eye groups things by
distance before it reads a word, so when the gaps are equal or in the wrong order, groups fall
apart even if the fonts and colors are perfect. The skill compares pairs of gaps, names what
stuck to what, and proposes values that follow one rule.

## The rule

**Related things sit closer than unrelated things, and gaps grow from the inside out.**

```
line gap in a paragraph
  < heading <-> its own text, label <-> field, icon <-> caption
  < between sibling items (rows, fields, menu items)
  < between groups inside a component
  <= padding of the component
  < between page sections
```

<p align="center">
  <img src="skills/spacing-ladder/assets/examples/01-product-card.png" alt="Product card, BAD on the left and GOOD on the right, with the gaps measured. In the bad card the title is 6 from the photo and 14 from its description. In the good card it is 18 from the photo and 6 from its description." width="720">
</p>

On the left the title is stuck to the photo (6) and far from its own text (14), and the padding
(10) is the smallest gap in the card. On the right the title sits with its text (6) and away from
the photo (18), and the padding (24) is the largest gap inside.

## Install

```bash
npx skills add Free-cat/spacing-ladder
```

This uses the open [`skills`](https://github.com/vercel-labs/skills) CLI. It finds the agents on
your machine (Claude Code, Codex, Cursor and others) and copies the skill to the right folder.

| To do this | Run |
|---|---|
| Install for all your projects | `npx skills add Free-cat/spacing-ladder -g` |
| Install for one agent only | `npx skills add Free-cat/spacing-ladder -a claude-code` |
| See what the repository contains | `npx skills add Free-cat/spacing-ladder --list` |
| Get a newer version | `npx skills update spacing-ladder` |
| Remove the skill | `npx skills remove spacing-ladder` |

<details>
<summary>Claude Code plugin, Codex, Cursor, Gemini CLI, manual</summary>

**Claude Code plugin**

```
/plugin marketplace add Free-cat/spacing-ladder
/plugin install spacing-ladder@spacing-ladder
```

**Codex**

```bash
codex plugin marketplace add Free-cat/spacing-ladder
codex plugin add spacing-ladder --marketplace spacing-ladder
```

Codex reads the same `.claude-plugin/marketplace.json`. Or use `npx skills add ... -a codex`.

**Cursor, Gemini CLI.** The repository has a `.cursor-plugin/plugin.json` and a
`gemini-extension.json` that point at the same `skills/` folder. Neither was tested in the app,
and Cursor's own docs describe a separate `.cursor-plugin/marketplace.json` that this repository
does not have yet. Use `npx skills add Free-cat/spacing-ladder -a cursor` instead.

**Manual.** Copy `skills/spacing-ladder` into the skills folder of your agent (for Claude Code:
`~/.claude/skills/` or `.claude/skills/` in a project).

The `npx skills`, Claude Code and Codex paths were checked locally against a clone of this
repository.

</details>

## Use

Give the agent the image and ask in your own words:

- "Here is our pricing card. It feels cheap and cramped, but I can't say why."
- "Which of these two headers has better spacing, A or B?"
- "Settings screen from the iPhone build. Give me numbers for the dev."
- "Designer handed me this form. Quick sanity check on the spacing, is anything wrong?"

You get a report in a fixed format:

1. the scale of the image (1x, 2x, 3x), so the numbers are right;
2. the first impression: the blobs the eye sees, and how that differs from the meaning;
3. the groups by meaning;
4. each violation as a comparison of two gaps, with a fix value;
5. what already works, so a fix does not break it;
6. a final ladder of values that you can check for order.

A design that is already good ends in "No serious violations", with what works. The skill does
not invent problems.

See four full examples in [`examples/`](examples/): a cramped card, a good form, a 2x phone
screen and two headers compared.

It does **not**: turn a design into code, draw a new layout, pick fonts or colors, check
contrast, or review copy.

## How it works

The agent judges by eye. It does not measure pixels with a script: vision compares "this is
bigger than that" reliably and absolute pixels poorly. So every finding is a comparison of two
gaps, and numbers are given as estimates. The first step is the scale, because a wrong scale makes
every number wrong by a factor of two.

A violation is a pair of gaps that groups wrongly: a difference that is needed but missing (the
gaps are about equal), or an order that is inverted (something sits closer to a foreign group than
to its own). A pair in the right order that is only 1.2-1.5x apart is a minor note, not a
violation, and a visible border or card can group by itself, so padding may exceed the gap between
cards.

```
skills/spacing-ladder/
├── SKILL.md                 # the rule, the review procedure, the report format, the scale for fixes
├── references/examples.md   # a walkthrough of six BAD/GOOD examples: what the eye sees, which numbers explain it
└── assets/examples/         # the six images, with measurements (read on demand)
```

## How it was tested

Four cases on fresh screenshots that are not in the skill (a pricing card with planted faults, a
good signup form, a 2x phone screen, two headers to compare), each checked against a list of
assertions, with and without the skill:

| | Without the skill | With the skill |
|---|---|---|
| Assertions passed | 19 of 24 | 24 of 24 |

Read this with care: one run per cell, and the grading was done by the author, not by an
independent grader. Without the skill the model already finds the large faults and stays quiet on a
good design; the skill adds the scale step, a comparison of two gaps for every finding, a check
that the proposed values are in order, and a fixed report. On a login page, the eight gaps the
skill reported were checked against the screenshot pixels and all were within 1-2 px. The cases,
how to run them and what is not measured yet are in [`evals/`](evals/README.md).

## Limits

- The skill reviews what it sees in one image. It cannot know your breakpoints, your design tokens
  or your brand rules. If your project has its own spacing scale, tell the agent and it uses yours.
- The numbers in "Scale for fixes" are a starting point (base 4/8).
- Cursor and Gemini CLI installs are not tested. Whether the skill description picks the skill for
  the right requests is not measured yet.
- Tested with one model family.

## Credits

The rule is an application of the Gestalt law of proximity. See the Nielsen Norman Group article
[Proximity Principle in Visual Design](https://www.nngroup.com/articles/gestalt-proximity/). The
rule text, the ladder, the examples and the images were written for this project; the images are
drawn from simple HTML, not taken from real products.

## Related

[`laws-of-ux`](https://github.com/Free-cat/laws-of-ux) reviews and fixes UI **code** against the 30
Laws of UX (Fitts's, Hick's, Jakob's and others), with a researcher, critic and fixer. Use
`spacing-ladder` when you have a **screenshot** and the question is spacing or grouping. Use
`laws-of-ux` when you have source files and want a wider UX audit.

## Security

Read a skill before you install it: a skill is a set of instructions that your agent follows. This
one has no scripts and no network access. See [SECURITY.md](SECURITY.md).

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). Bug reports about wrong reviews are very welcome, there is
an issue template for them.

## License

[MIT](LICENSE)
