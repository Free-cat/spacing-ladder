**Scale:** 1x. Numbers are CSS px, estimated by eye (about +/-2 px).

**Verdict:** B has better spacing and grouping. A needs fixing.

## First impression

A reads as one even row of about ten items: logo, four links, two icons, Log in and Sign up. Nothing separates from anything else. B reads as three blobs: the logo, the nav links, and the actions on the right of the nav.

## Groups by meaning

- Header bar
  - Brand: diamond logo and "Orbit"
  - Primary nav: Product, Pricing, Docs, Blog
  - Actions: two icon buttons, Log in, Sign up

## Violations (most serious first)

1. **Header A, all groups** - every gap is about 28: logo to Product, between links, Blog to icon, icon to icon, icon to Log in, Log in to Sign up. Nav items, groups and actions are all equally close, so the logo and the icons read as part of the nav list. **Fix:** nav items 24, icon pair 12, Log in to Sign up 16, between groups (logo / nav / actions) 48.

2. **Header A, balance** - the actions end at about x 687 of a 940 px bar, leaving about 283 px empty on the right. This is not a gap rule violation, but the groups cluster left. **Fix:** push the actions group to the right edge with side padding 24.

## What already works

- Header B: nav items are about 20 apart, which is clearly tighter than the group gaps (about 72 logo to nav, about 72 nav to icons). The three groups read as three groups.
- Header B: the icon pair (12) is tighter than Log in to Sign up (16), so the two icons read as one unit.
- Header B: its side padding (about 26) matches the bar, and the bar groups are allowed to sit far apart.

## Minor notes (optional)

1. Header B, icon pair 12 vs Log in to Sign up 16 is only about 1.3x. The order is right, so it can stay as it is.
2. Header B, the right side is still empty (about 255 px). Pinning the actions to the right edge would make the groups more balanced. Optional.

## Final ladder

Header A after the fix, in order: icon pair 12, Log in to Sign up 16, nav items 24, between groups 48, side padding 24. Monotonic: inside group (12, 16) < between siblings (24) < between groups (48).
