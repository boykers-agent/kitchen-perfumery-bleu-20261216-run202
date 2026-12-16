"""Kitchen Perfumery inspired-by Bleu de Chanel recipe entry."""

import os

MAX_CHARS = 800
OILS_G = 1.5 + 0.5 + 1.5 + 1.0 + 1.5 + 1.2 + 0.8
assert abs(OILS_G - 8.0) < 1e-9 and abs(OILS_G + 42.0 - 50.0) < 1e-9
ENTRY = "Kitchen Bleu, inspired-by (50 g): top lemon oil 1.5 g, mint oil 0.5 g; heart grapefruit oil 1.5 g, ginger oil 1.0 g; base cedarwood oil 1.5 g, sandalwood oil 1.2 g, incense oil 0.8 g. Oils total 8.0 g + 42.0 g perfumer's alcohol = 50.0 g. On a 0.1 g scale, put the base oils in a clean glass bottle, add heart oils, then top oils last; pour in alcohol, cap and shake 30 seconds. Macerate 14 days in a cool, dark cupboard, shaking gently daily in week one; rest 2 days and coffee-filter into a spray bottle if cloudy. Patch test: dab a little inside your elbow, wait 24 hours, and skip it if red or itchy; keep off broken skin and eyes."


def entry_text() -> str:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    print(entry_text())


if __name__ == "__main__":
    main()
