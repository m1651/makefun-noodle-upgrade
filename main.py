"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single mouth-watering sentence naming the one best upgrade
for a packet of instant noodles to /output/entry.txt.
"""

import os


def build_sentence() -> str:
    upgrade = "a soft-boiled egg with a jammy golden yolk"
    payoff = "that melts into the broth"
    finish = "turning cheap noodles into a silky, restaurant-grade ramen"
    return f"Drop in {upgrade} {payoff}, {finish}."


def main() -> None:
    sentence = build_sentence()
    assert 1 <= len(sentence) <= 180, f"entry is {len(sentence)} chars"
    assert sentence.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(sentence)
    print(sentence)


if __name__ == "__main__":
    main()
