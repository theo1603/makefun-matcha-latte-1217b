from pathlib import Path

ENTRY = "Iced Matcha Latte\n4g ceremonial matcha, 60g water, 180g cold milk, 10g honey, 120g ice.\n1. Sift matcha into a bowl. Add 30g water at 75°C; whisk to a smooth paste. Add rest of water and honey; whisk in a W motion 20 seconds, until frothy, no clumps.\n2. Pour milk over ice in a tall glass.\n3. Slowly pour matcha over a spoon's back just above the milk, so it floats as a green layer. Stir and drink.\nTip: Use 75°C water, never boiling—above 80°C matcha turns bitter; 75°C keeps it sweet and vivid."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
