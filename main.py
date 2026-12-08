#!/usr/bin/env python3
"""Write the Milo Animation Formula to entry.txt.

Stdlib only. The output directory comes from MAKEFUN_OUTPUT_DIR
(default /output), never hardcoded.
"""

# Output: entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
# Deterministic: fixed FORMULA text and seed 42, so re-runs are byte-identical.
import os

FORMULA = (
    "MILO SCENE-LOCK FORMULA\n"
    "CHAR LOCK \u2014 paste verbatim in every scene prompt: 'Milo, small orange "
    "tabby cat, round face, white chest patch, green eyes, short red scarf, "
    "same proportions and palette in every shot.'\n"
    "TEMPLATE: [CHAR LOCK] + [scene, action] + [camera] + [light] + "
    "[sound lock]. 24fps, 1024x576, 8s per scene, seed 42 fixed.\n"
    "SOUND LOCK: rain loop at -18dB, lantern hum 220Hz sine, piano 72bpm; "
    "identical mix in every scene, no new instruments.\n"
    "SCENES: 1 Rainy street \u2014 Milo shelters under an awning, dolly-in. "
    "2 The lantern \u2014 warm glow against blue rain, close-up on Milo's eyes. "
    "3 The glow spreads \u2014 lantern lights the street, slow orbit. "
    "4 Home \u2014 window glow, crane up.\n"
    "WORKFLOW: stills at seed 42 \u2192 image-to-video, motion 5, camera fixed "
    "\u2192 upscale 2x \u2192 teal-orange grade \u2192 sound mix. Check each scene "
    "against CHAR LOCK before the next.\n"
    "LOOK: cool blue rain vs warm amber lantern, soft rim light, shallow "
    "depth of field throughout."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"formula is {len(text)} chars, must be 1-1000"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
