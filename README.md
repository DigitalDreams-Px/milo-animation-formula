# Scene-Locked: The Milo Animation Formula

[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/DigitalDreams-Px/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/DigitalDreams-Px/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A tiny Python program (stdlib only) that writes the Milo Animation Formula —
a scene-locked prompt template, character lock, sound lock, workflow and
scene-by-scene application for AI animation video of Milo the Orange Cat
and the Rain Lantern.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

It writes the formula (941 characters, well under the 1000-character gate)
to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

## The formula

MILO SCENE-LOCK FORMULA
CHAR LOCK — paste verbatim in every scene prompt: 'Milo, small orange tabby cat, round face, white chest patch, green eyes, short red scarf, same proportions and palette in every shot.'
TEMPLATE: [CHAR LOCK] + [scene, action] + [camera] + [light] + [sound lock]. 24fps, 1024x576, 8s per scene, seed 42 fixed.
SOUND LOCK: rain loop at -18dB, lantern hum 220Hz sine, piano 72bpm; identical mix in every scene, no new instruments.
SCENES: 1 Rainy street — Milo shelters under an awning, dolly-in. 2 The lantern — warm glow against blue rain, close-up on Milo's eyes. 3 The glow spreads — lantern lights the street, slow orbit. 4 Home — window glow, crane up.
WORKFLOW: stills at seed 42 → image-to-video, motion 5, camera fixed → upscale 2x → teal-orange grade → sound mix. Check each scene against CHAR LOCK before the next.
LOOK: cool blue rain vs warm amber lantern, soft rim light, shallow depth of field throughout.
