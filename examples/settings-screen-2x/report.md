# Settings screen (iPhone): spacing review

**Scale:** 2x (image 780 px wide, screen about 390 pt). Numbers below are in pt and estimated by eye, so read them as "about".

## First impression

Three blobs read: the header, the Account card, and a stack made of the Preferences card and the Log out card, which look like one block. Inside each card the icons form their own column of squares, so the labels look like a second column. Account and Preferences do not read as two sections: the gap between them is about the same as the gap between each heading and its own list.

## Groups by meaning

- Screen
  - Header: "Settings"
  - Section Account: heading, card with Profile, Email and password, Payment methods
  - Section Preferences: heading, card with Notifications, Language, Appearance
  - Action: Log out (its own block, destructive)
- Each row: icon, label

## Violations (most serious first)

1. **Icon to label, in every row** - icon-to-label gap about 34, row-to-row gap about 24. The icon sits closer to the icon of the next row than to its own label, so the icon column detaches from the text. **Fix:** icon-to-label 8.

2. **Section headings** - card bottom to "PREFERENCES" about 25, "PREFERENCES" to its card about 25. "ACCOUNT" has the same pattern (header to heading about 24, heading to card about 24). The heading floats equally between two blocks, and the sections do not separate. **Fix:** 48 between sections, heading to its own card 16.

3. **Log out and the Preferences card** - gap about 8, against a section gap of about 25 today. Log out reads as the last row of Preferences. **Fix:** 48 above Log out, the same as between sections, because it is its own block.

4. **Card padding against row gap** - card top and bottom padding about 16, row-to-row gap about 24. The card does not breathe more than its content: the first and last rows sit close to the card edge. **Fix:** card padding 24, row-to-row gap 16 (row pitch 40). If the 44 pt tap target must stay, add invisible hit padding to each row rather than a visible gap.

## What already works

- One 16 pt side gutter: the title, the section labels and the card edges all align at x = 16.
- Row pitch is the same in both cards (48 now), and each icon is vertically centred on its label.
- Top and bottom padding is the same in both cards, so the two cards match.

## Final ladder

icon to label 8 -> row-to-row gap 16 -> heading to its own card 16 -> card padding 24 -> between sections and Log out 48

Checked: each step is larger than the one before it. Icon-to-label (8) is half the row gap (16). Card padding (24) exceeds the row gap (16). Heading to content (16) equals the item step and is well under the section gap (48). Log out (48) matches the section gap.
