import os

ENTRY = """FORMULA (swap only brackets): Studio e-commerce photo of [PRODUCT: color/material, exact label], [HERO DETAIL], fills 75% frame, centered on [SURFACE], [BACKGROUND: seamless color], [LIGHTING: softbox side + fill/rim], [ANGLE: 3/4, eye-level/top-down], [LENS: 85mm, f/8], [STYLE: premium/minimal], true color, crisp texture, soft shadow, square crop, no hands, props, text, watermark, distortion.
EXAMPLE: Studio e-commerce photo of a sage-green matte 500ml steel bottle, exact white logo, brushed-steel cap, fills 75% frame, centered on pale stone, seamless warm-cream gradient, softbox upper-left, fill right, rim behind, 3/4 eye-level, 85mm f/8, clean premium, true color, crisp powder-coat, soft shadow, square crop, no hands, props, text, watermark, distortion."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
