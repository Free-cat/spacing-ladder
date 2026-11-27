**Scale:** 1x. The screenshot is about 460 px wide and the card about 340 px, so all numbers are CSS px and are estimates by eye.

## First impression

The card reads as one dense block. The feature list runs straight into the button, so the list and the CTA look like one group. The plan name and the badge above it sit about as far apart as the name is from the price, so the badge floats. The content also sits very close to the card edge, which makes the whole card feel pressed in.

## Groups by meaning

- Card
  - Header: "Most popular" badge, plan name "Pro plan", price "$29 / month"
  - Feature list: four rows, each a check icon plus a label
  - CTA: "Start free trial" button

## Violations (most serious first)

1. **Icon to label in the feature rows** - icon to label about 36 vs gap between rows about 8. Each check sits closer to the neighbouring row than to its own label, so the icons read as a separate column and the labels sit in an indented column with a void between. **Fix:** icon to label 8; text starts 8 px after the icon's right edge.
2. **CTA to feature list** - last feature to button about 9 vs gap between feature rows about 8. The button is as close to the list as the list items are to each other, so it reads as a fifth row. **Fix:** features to CTA 24.
3. **Badge to plan name** - badge to name about 26 vs name to price about 31. The badge is about as far from its own title as the title is from the price, so it floats. **Fix:** badge to name 8; name to price 20.
4. **Card padding** - card edge to content about 10 vs gaps inside the card about 26 to 31. The container breathes less than its content, so every element looks pressed against the edge. This is the main reason the card feels cramped. **Fix:** card padding 28 on all sides.
5. **Side padding in the button** - text to left and right edges about 8 vs top and bottom about 12. The label nearly touches the sides. **Fix:** horizontal padding 20 to 24 (button about 130 px wide), or make the CTA full width of the content column.

## Minor notes (optional)

- Price to first feature row about 13 vs gap between feature rows about 8 (about 1.6x, right order). It can stay as is or go to 16.

## What already works

- The feature rows are evenly spaced (pitch about 26) and share one left column, so the list reads as a list.
- The price hierarchy is clear: a large bold number with a lighter "/ month" suffix.
- Corner radius, soft shadow and the single accent colour are consistent and do not need changes.

## Final ladder (CSS px)

icon to label 8, between feature rows 12, badge to name 8, name to price 20, price to features 20, features to CTA 24, card padding 28.

Check: 8 < 12 < 20 <= 24 <= 28. Each level is larger than the one inside it, and the padding is at least the gaps between groups. Page sections are not part of this card, so no value is set for them.
