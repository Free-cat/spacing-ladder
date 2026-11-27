# Walkthrough of the reference examples

Every image in `assets/examples/` is built the same way:

- **top row**: clean BAD (left) and GOOD (right) versions, as a user sees them;
- **bottom row**: the same versions measured. A bar is a gap and the number is its size in CSS px. The blue backing around an element is container padding; for small containers (button, header, form) the padding values are written under the element as `padding top/right/bottom/left`. Red bars are gaps in the bad version, green bars in the good one.

How to learn from an example: look at the top row first and say *what exactly* looks sloppy on the left. Then look at the measurements and find the numbers that explain it. The goal is to see the same thing in a screenshot that has no measurements.

The sources are in `tools/render_examples.py`; the numbers below are the numbers used there.

---

## 01-product-card.png - product card

**Meaningful groups:** photo / text (name + description) / button.

| Gap | Bad | Good |
|---|---|---|
| card padding (top / sides / bottom) | 10 / 8 / 14 | 24 / 24 / 24 |
| photo -> name | 6 | 18 |
| name <-> description | 14 | 6 |
| line gap in the description | loose (line-height 1.9) | tight (line-height 1.4) |
| description -> button | 12 | 22 |

**What the eye sees in the bad version:**
- the photo almost touches the card edges: the sides are thinner than any gap inside;
- the name is stuck to the photo and cut off from its description: 6 to the photo, 14 to the description. The name reads as a caption of the picture, not as the heading of the text;
- the description falls apart into lines: the space between lines is comparable to the gap after the name, so name, description and lines look like one even column with no group;
- the button sits nearly as close to the text as the lines do to each other.

**What the good version fixes:** padding 24 is the largest gap inside (the button gap is 22, so the ladder holds); the name is closer to its description (6) than to the photo (18), so three groups read at once; the button is set apart (22).

**How to recognise it in a real screenshot:** compare what the card title is closer to, the image or its own text. Compare the width of the white margin at the sides with the gaps inside.

---

## 02-icon-list-card.png - icon + label list in a card

**Meaningful groups:** heading / list; inside a row, icon + caption.

| Gap | Bad | Good |
|---|---|---|
| card padding | 12 / 10 | 22 |
| heading -> list | 8 | 16 |
| between rows | 6 | 14 |
| icon <-> caption | 30 | 12 |

**What the eye sees in the bad version:** the icons form one column and the captions another. The cause: an icon is 30 from its caption, five times farther than rows are from each other (6), so by proximity the eye joins icons vertically instead of joining an icon with its text. There is also almost no air on the left: the card edge is close to the icons.

**Correct chain:** icon <-> caption (12) < row step (14) < heading -> list (16) < padding (22).

**How to recognise it in a real screenshot:** see what lines up into "columns". If the icons form their own column and the text another, the icon-caption link is lost.

---

## 03-form.png - form: fields and button

**Meaningful groups:** [label + field] x 2 form the field group / the action button.

| Gap | Bad | Good |
|---|---|---|
| label <-> field | 0 | 6 |
| field padding (vertical / sides) | 12 / 5 | 11 / 14 |
| field <-> next label | 12 | 16 |
| last field -> button | 10 | 28 |
| button padding (vertical / sides) | 10 / 8 | 11 / 22 |
| icon <-> text in the button | 18 | 8 |

**What the eye sees in the bad version:**
- the label lies right on the field border and is jammed against it;
- the text in the field hugs the left border: side padding is less than half the vertical;
- the button is closer to the last field than the fields are to each other, so it reads as one more field, not as the closing action;
- inside the button the check mark is farther from the word than the word is from the button edge: the icon drops off and the button looks unbalanced.

**Correct:** label <-> field is small but not zero; fields 16 apart; clearly more before the button (28); inside the button icon <-> text (8) is less than padding (22).

**How to recognise it in a real screenshot:** compare "last field -> button" with "field -> field": the first must be clearly larger. Look at the text inside fields and buttons: is there equal air on the left and on top?

---

## 04-typography.png - heading + paragraph pairs

**Meaningful groups:** two pairs "Heading N + paragraph".

| Gap | Bad | Good |
|---|---|---|
| line gap in the paragraph | loose (line-height 1.9) | tight (line-height 1.45) |
| heading <-> its paragraph | 16 | 8 |
| between pairs | 12 | 32 |

**What the eye sees in the bad version:** lines, headings and paragraphs are all laid out about evenly, so the eye does not see two blocks. Worse, "Heading two" is closer to the end of the *first* paragraph (12) than to its own (16), so it visually belongs to the wrong text.

**Correct chain:** line gap < heading <-> paragraph (8) << between pairs (32). The largest gap is between meaningful groups.

**How to recognise it in a real screenshot:** for each heading compare the space above it and below it. Above must be clearly larger: the heading sticks to its own content.

---

## 05-header.png - header

**Meaningful groups:** logo / navigation (Menu, Prices, Blog) / actions (search, favourites, Sign in).

| Gap | Bad | Good |
|---|---|---|
| header padding (vertical / sides) | 10 / 8 | 16 / 22 |
| between menu items | 18 | 14 |
| between groups | 18 | 28 |
| inside the actions group | 18 | 8 |

**What the eye sees in the bad version:** all elements are on the same step, an unbroken chain of 7 items with no groups; it is unclear where navigation ends and actions begin. The logo almost touches the left edge.

**Correct:** tight inside groups (8-14), twice as much between groups (28), air at the edges (22).

**How to recognise it in a real screenshot:** squint; you should see three blobs. If the header reads as one even line, the groups are not separated. Also check that groups are not separated only because they were stretched across the full width: on a narrow screen they will stick together.

---

## 06-page-rhythm.png - rhythm of page blocks

**Meaningful groups:** three blocks "block heading (narrow bar) + content (wide rectangle)".

| Gap | Bad | Good |
|---|---|---|
| block heading -> its content | 13, 27, 19 | 16, 16, 16 |
| between blocks | 34, 21 | 40, 40 |

**What the eye sees in the bad version:** the second block's heading is farther from its content (27) than the second block is from the third (21), so the third block's heading visually slides toward the second. Gaps differ for no reason and the page "jerks".

**Correct:** two values for the whole page: one inside a block (16), another, clearly larger, between blocks (40). Even when the ladder holds, random numbers break the rhythm.

**How to recognise it in a real screenshot:** run your eye down the whole page and compare all gaps between sections with each other, and all "section heading -> content" gaps with each other. Similar places must look the same.
