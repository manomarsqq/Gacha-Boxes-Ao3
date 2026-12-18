# Gacha Boxes for AO3

Turns Omni Gacha and Chaos Gacha boxes into cards, quest boards and panels for an AO3 chapter.

**To use it:** open the builder at https://manomarsqq.github.io/Gacha-Boxes-Ao3/, or open `index.html` in a browser. Nothing to install.

1. **Once per work:** copy the Work Skin. On AO3, go to Dashboard → Skins → My Work Skins → Create Work Skin, and paste it into the CSS box. Then pick it on the work's Edit page.
2. Paste the plain boxes from your chapter, or the whole chapter, and press **Turn into boxes**. You can also fill one in by hand.
3. Pick a look, copy the boxes, and paste them into the chapter with the editor set to **HTML**.

A work can only use one Work Skin. If yours already has one, paste this CSS underneath it. Every class here starts with `gx-`, so it won't touch your other boxes.

## What it makes

- **Boxes:** item pulls, Chaos Gacha pulls, quests, quest boards, feats, curses and ticket stubs.
- **Looks:** Star card, Panel, Terminal, Bronze plate and Field issue.
- **Sealed tokens:** the reader taps the token to see what was inside.
- **Rank and rarity colours** are the ones the two sites use.

To change a box later, paste its code back in.

## Files

- `index.html`: the builder, with the skin copied inside it.
- `gacha-work-skin.css`: the Work Skin. Edit this one, then run `py build.py` in this folder. It checks the CSS against AO3's rules and copies it into `index.html`.

Readers who hide creator styles, or download the work, get the same text as plain paragraphs.
