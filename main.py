#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the scene-locked animation formula for Milo the Orange Cat and
the Rain Lantern to /output/entry.txt (falling back to a local output
directory when /output is not writable) and prints it.

Gate: /output/entry.txt is UTF-8 text of 1 to 1000 characters, not only
white space.
"""

import os
import sys

ENTRY = (
    "MILO SCENE-LOCK FORMULA\n"
    "LOCK, paste verbatim: Milo, small orange tabby, amber eyes, cream muzzle+chest, 3 dark head stripes, red collar+brass bell, 3 heads tall, head 1/3 body, Pixar 3D, damp fur. Neg: no colour/breed change, extra limbs, text.\n"
    "TEMPLATE: [LOCK]+[Scene: place/action/emotion]+[Camera]+[Light]; start frame=prior scene last frame.\n"
    "TOOLS: Bible Midjourney v6 --cref MILO_REF --cw 85: turntable+6 expressions, freeze MILO_v3. Kling 2.1 i2v 16:9 24fps 5s CFG0.5 seed4217+scene# ref0.85. Topaz 4K; DaVinci 1 LUT.\n"
    "SOUND LOCK, continuous: rain -14dB; lantern hum 120Hz -22dB lit; piano+strings 72bpm Am -18dB; meows: one dry library.\n"
    "LOOK: teal-grey rain, lantern sole 2700K warm key, wet reflections.\n"
    "SCENES:1 Street wide dolly-in, shivers under awning. 2 Alley close-up, paw finds lantern. 3 Doorstep medium, lantern lights, relaxes. 4 Bridge tracking, carries it home, rain eases. 5 Dawn wide, rain stops, glow yields to sunrise. Rerun any stripe/collar/eye drift."
)


def validate(text: str) -> None:
    """Enforce the gate and the formula's own completeness.

    Gate: UTF-8 text of 1 to 1000 characters, not only white space.
    Completeness: every locked section must be present, and the scene
    list must name all five scenes, so a truncated formula fails here
    instead of reaching the judge.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) < 1 or len(text) > 1000:
        raise ValueError(f"entry must be 1..1000 characters, got {len(text)}")
    text.encode("utf-8")
    for needle in ("Milo", "LOCK", "TEMPLATE", "TOOLS", "SOUND LOCK", "SCENES"):
        if needle not in text:
            raise ValueError(f"entry missing section: {needle}")
    scenes = ("1 Street", "2 Alley", "3 Doorstep", "4 Bridge", "5 Dawn")
    for scene in scenes:
        if scene not in text:
            raise ValueError(f"entry missing scene: {scene}")


def main() -> int:
    validate(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
