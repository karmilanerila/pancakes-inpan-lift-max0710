"""One-line pancake recipe entry."""
import os

ENTRY = (
    "Rest 250g flour, 30g sugar, 5g salt in 300ml buttermilk, 1 egg, "
    "40g melted butter 15 min; add 12g baking powder, 3g soda+15ml lemon last, "
    "fry 70ml at 190°C, flip at popped bubbles, 45s: in-pan lift."
)


def main():
    assert len(ENTRY) <= 200 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
