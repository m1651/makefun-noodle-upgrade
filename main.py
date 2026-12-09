import os

ENTRY = "Crack a jammy six-minute egg over the steaming noodles so its runny golden yolk spills into the fragrant broth, turning the salty soup silky, glossy, and restaurant-worthy."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    assert 1 <= len(ENTRY) <= 180
    assert "\n" not in ENTRY
    assert ENTRY.strip()
    assert ENTRY == ENTRY.strip()
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == ENTRY

if __name__ == "__main__":
    main()
