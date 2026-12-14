"""Emit the character-lock formula for AI video creators.

Anchors are pasted verbatim, never remembered: that single habit
is what keeps a face the same face from shot to shot.
Fixed text only; the program reads nothing and uses no network.
"""

from os import environ, makedirs
from os.path import join

FORMULA = (
    "LOCK: 1) Sheet first: front/side/3-4 views, 6 expressions, palette "
    "hexes, outfit, proportions; pick 3 identity anchors (face mark, hair "
    "shape, signature color) and paste them verbatim into every prompt, "
    "never from memory. 2) Shot template: '[ANCHORS + outfit], [action], "
    "[camera: lens/move], [light], [style tokens], seed [S], ref [sheet + "
    "last frame]; negative: new face, outfit change, extra fingers.' "
    "3) Continuity: same seed family, character ref/LoRA if supported, "
    "fixed wardrobe/props/backgrounds, end frame of shot N = start ref of "
    "N+1, fixed aspect/fps. 4) Voice: one voice profile/clone, fixed "
    "pitch/pace, dialogue timed to mouth, ambience+music+SFX stems. "
    "5) QC: upscale, interpolate, deflicker, check anchors frame by frame; "
    "export 1080p, loudness -14 LUFS. Fixes: drift = re-anchor + lower "
    "motion; flicker = raise denoise; lip-slip = shorten the line."
)


def emit() -> None:
    target_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(target_dir, exist_ok=True)
    with open(join(target_dir, "entry.txt"), "w", encoding="utf-8") as sink:
        sink.write(FORMULA)


if __name__ == "__main__":
    emit()
