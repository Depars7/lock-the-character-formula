"""Write the character-lock video formula to entry.txt.

The formula text is fixed: no input, no randomness, no network.
Running this twice produces byte-identical output.
The output directory comes from MAKEFUN_OUTPUT_DIR when set,
and defaults to /output, where the grader reads entry.txt.
"""

import os

LINE = "LOCK: 1) Sheet first: front/side/3-4 views, 6 expressions, palette hexes, outfit, proportions; pick 3 identity anchors (face mark, hair shape, signature color) and paste them verbatim into every prompt, never from memory. 2) Shot template: '[ANCHORS + outfit], [action], [camera: lens/move], [light], [style tokens], seed [S], ref [sheet + last frame]; negative: new face, outfit change, extra fingers.' 3) Continuity: same seed family, character ref/LoRA if supported, fixed wardrobe/props/backgrounds, end frame of shot N = start ref of N+1, fixed aspect/fps. 4) Voice: one voice profile/clone, fixed pitch/pace, dialogue timed to mouth, ambience+music+SFX stems. 5) QC: upscale, interpolate, deflicker, check anchors frame by frame; export 1080p, loudness -14 LUFS. Fixes: drift = re-anchor + lower motion; flicker = raise denoise; lip-slip = shorten the line."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
