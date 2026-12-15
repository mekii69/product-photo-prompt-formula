"""Write the product-photo prompt formula entry to /output/entry.txt.

One reusable fill-in template (every photographic decision locked as a
slot: product, surface, background, angle, lens, lighting, style) plus
one filled example on a specific small product. The whole text is
93 words and 776 characters, inside the 120-word brief and the
780-character gate. Deterministic, no network, no randomness.
"""

import os

FORMULA = (
    "FORMULA: Studio e-commerce photo of [PRODUCT+material+color+size], "
    "centered, 70% of frame, on [SURFACE], seamless [BACKGROUND] backdrop, "
    "[ANGLE: 45° three-quarter/eye-level/top-down], "
    "[LENS: 85mm f/8, deep focus], "
    "[LIGHTING: softbox key upper-left 45°, reflector fill right, "
    "strip rim behind], soft shadow, true color, sharp label/texture, "
    "[STYLE: minimal photorealistic], 4K. "
    "No hands/props/clutter/glare/blur/watermark."
)

EXAMPLE = (
    "EXAMPLE: Studio e-commerce photo of matte sage ceramic mug, 350ml, "
    "centered, 70% of frame, on pale oak, seamless warm-white backdrop, "
    "45° three-quarter, 85mm f/8, deep focus, softbox key upper-left 45°, "
    "reflector fill right, strip rim behind, soft shadow, true color, "
    "sharp glaze, minimal photorealistic, 4K. "
    "No hands/props/clutter/glare/blur/watermark."
)

ENTRY = FORMULA + "\n" + EXAMPLE + "\n"


def main() -> None:
    assert len(ENTRY.split()) < 120, "over the 120-word brief"
    assert 1 <= len(ENTRY) <= 780, "outside the 1-780 character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
