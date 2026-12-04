ENTRY_LINE = "Egg-Crunch Yogurt Bowl: 2 eggs, 40g oats, 100g yogurt, 50g frozen peas. 1) Microwave oats+peas 90 sec. 2) Fry eggs 3 min. 3) Layer oats, veg, eggs, yogurt. ~24g protein, 8 min, under $1."

import os

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY_LINE.strip())
    with open("/output/entry.txt", "r") as f:
        content = f.read().strip()
    assert len(content) <= 200, f"Entry line too long: {len(content)} chars"
    print(content)
    print(len(content))

if __name__ == "__main__":
    write_entry()