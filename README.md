# Gacha Boxes for AO3

Turns Omni Gacha and Chaos Gacha boxes into cards, quest boards and panels for an AO3 or Fiction.live chapter. The switch at the top of the builder picks the site.

**To use it:** open the builder at https://manomarsqq.github.io/Gacha-Boxes-Ao3/, or open `index.html` in a browser. Nothing to install.

1. **Once per work:** copy the Work Skin. On AO3, go to Dashboard → Skins → My Work Skins → Create Work Skin, and paste it into the CSS box. Then pick it on the work's Edit page.
2. Paste the plain boxes from your chapter, or the whole chapter, and press **Turn into boxes**. You can also fill one in by hand.
3. Pick a look, copy the boxes, and paste them into the chapter with the editor set to **HTML**.

A work can only use one Work Skin. If yours already has one, paste this CSS underneath it. Every class here starts with `gx-`, so it won't touch your other boxes.

## What it makes

- **Boxes:** item pulls, Chaos Gacha pulls, quests, quest boards, feats, curses and ticket stubs.
- **Looks:** Star card, Panel, Terminal, Bronze plate, Field issue and Pixel shop (a menu window in an old RPG).
- **It reads what you paste:** the usual chapter boxes, `omni_roll.py`'s output, this page's own code, and the 8-bit text boxes (the ones framed in ╔ ║ ╚ lines) that `box.py` prints in the Bleach vault: items, curses and quest boards. Names in those come back in capitals, as the frame shows them.
- **Sealed tokens:** the reader taps the token to see what was inside.
- **Rank and rarity colours** are the ones the two sites use.

To change a box later, paste its code back in.

## Using it on Fiction.live

Fiction.live lets stories run scripts, so there a sealed token is a real button: the click opens it, and the box grows in where the seal was.

1. **Once per story:** open *Story Settings* and turn on scripting. Fiction.live only loads a story's CSS when scripting is on. Then open your story's CSS page (the story's address with `/css` on the end), paste the story CSS (the button in the builder, or `fiction-live.css`) and save. If the story already has CSS, paste this under it.
2. Switch the builder to **Fiction.live**, make the boxes and copy them.
3. In the chapter editor, add a **Scripting Code Block** and paste the code inside it. Boxes from different scenes each have a **Copy this box** button, for a block of their own.
4. Fiction.live shows a story's author the code instead of running it. The story CSS hides the loose code in a gacha block, so you see the boxes as readers will, each sealed token with its seal under it. To click a seal open, open the chapter in a private window.

To change a box later, copy the code back out of the code block and paste it into the builder. Several blocks pasted together all load.

Tested on a Fiction.live story in December 2026: readers can open the seals, and the author's view shows the boxes. It works the same way as the [Disco Elysium builder](https://github.com/manomarsqq/Disco-Elysium-Ao3).

Fiction.live saves `<` and `>` in a story's CSS as `&lt;` and `&gt;`, so `fiction-live.css` uses neither, not even in a comment. Keep it that way if you edit it.

It works on alpha.fiction.live too. Alpha puts `.fl-own` (the story area) in front of every rule, so no rule can start from something outside it, like `body`.

## Files

- `index.html`: the builder, with the skin copied inside it.
- `gacha-work-skin.css`: the Work Skin. Edit this one, then run `py build.py` in this folder. It checks the CSS against AO3's rules, copies it into `index.html` and writes `fiction-live.css`.
- `fiction-live.css`: the Fiction.live story CSS, made by `build.py`: the Work Skin plus the button that opens a sealed token. That last part lives in `index.html`, in the `fl-css` block.

Readers who hide creator styles, or download the work, get the same text as plain paragraphs.
