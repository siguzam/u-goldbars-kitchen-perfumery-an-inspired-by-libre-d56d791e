import os

TEXT = (
    "Kitchen Libre-inspired (original, not the proprietary formula), 10 g bottle: "
    "perfumer's alcohol 7.80 g; lavender oil 0.55 g; mandarin oil 0.35 g; "
    "blackcurrant bud absolute 0.10 g; petitgrain oil 0.20 g; orange blossom "
    "absolute 0.25 g; jasmine absolute 0.20 g; synthetic musk 0.25 g; vanilla "
    "absolute 0.15 g; cedarwood oil 0.10 g; ambroxan (ambergris-style) 0.05 g. "
    "1) Weigh oils/absolutes into a clean glass vial, swirl. 2) Add alcohol, "
    "cap, shake 30 seconds. 3) Rest dark and cool 14 days, shake daily; chill "
    "2 hours, filter if cloudy, bottle; spray lightly, it blooms lavender-"
    "vanilla. Patch test: dab a drop inside your "
    "elbow, wait 24 hours; stop if red or itchy. Keep away from flame/eyes."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
