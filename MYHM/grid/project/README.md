# MYHM nine-post grid: editable project

A non-destructive, scripted edit. The original uploads in `src/` are never altered.
Each tile's crop, white balance, exposure and local light are set in `edits.json`. Change a value, then run:

    python3 grade.py          # renders all tiles to out/ and builds grid_preview.jpg
    python3 grade.py 05       # re-renders one tile

Grade order: per-image white balance and exposure → highlight roll-off → selective colour (gym yellow, red equipment and turf muted; skin protected) → clarity on black cotton → filmic curve with open blacks → slate shadows and gentle warm highlights (skin protected) → print protect (keeps the blue ink true to the garment, about 14% muted) → focus lift and vignette → fine luminance grain.

| Tile | Source | Notes |
|---|---|---|
| 01 | back_D8289306 | Back view in the rack, 9:00 clock |
| 02 | IMG_0396 | Tighter crop of the BELFAST skyline ink on cotton |
| 03 | front_F14220B9 | Front torso at the cable machine |
| 04 | IMG_0480 | Mirror selfie flipped to true orientation, so MYHM reads correctly and the gaze leads right |
| 05 | hero_AF6F6A19 | **Hero / reference grade.** Fit and chest print read clearly |
| 06 | back_109ACFA3 | Back view, head turned towards the centre |
| 07 | IMG_0397 | Chest print on cotton, cropped below the shipping sticker |
| 08 | IMG_0487 | Back flat lay on the gym floor (exposure pulled down to match the set) |
| 09 | front_53A5E638 | Wide frame in the rack |
