---
name: taste-style-type
description: Use for type directions in Taste Skill and pages led by lettering.
---

# Typography as structure

Compare a sentence at three sizes. Try placing the example where line one ends.

For a new logotype run `node "<skill>/scripts/sign.mjs" "Name"`. Match one letter to the subject. Check `proof.html` wide and narrow. Keep the text in `sign.html` with `sign.css`. Preserve supplied marks.

For short names try `--display stacked` with `--title` or a break in `--words`. Check `proof.html`. Keep both fitted lines in `opening.css`.

Fit Latin type around a cutout with `node "<skill>/scripts/poster.mjs" "Title" --image object.webp --alt "description"`. See `use.txt`.

If a material defines the name, try `node "<skill>/scripts/cast.mjs" "Name" --material wool`. Chrome, lacquer and glass also take `--motion`. Keep the HTML text. Skip accent fonts.

At 320px and high zoom test translations, prices, accents and menu labels. Remove indents before shrinking type.

## Files not included

`sign.mjs`, `poster.mjs` and `cast.mjs` are in the skill `design-taste-frontend`. Install that skill beside this one; `<skill>` above means its folder.

Without these files, skip the calls and go on with the rest of the skill.

<!-- Changed by Cheezer AI, 2026-12-29: note on files that are not included -->
