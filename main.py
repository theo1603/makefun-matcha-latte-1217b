from pathlib import Path

ENTRY = "Iced Matcha Latte (1:45 matcha:milk)\n4g ceremonial matcha, 60g water, 180g cold milk, 10g honey, 120g ice.\n1. Sift matcha into bowl. Add 30g water at 75°C; whisk to paste. Add rest of water + honey; whisk brisk W strokes 20s, tips only, until foam forms, no clumps.\n2. Pour milk over ice in tall glass.\n3. Pour matcha slowly over spoon's back just above milk to float a layer. Stir, drink at once before ice dilutes it.\nTip: Never boiling—above 80°C turns bitter; 75°C keeps it sweet, vivid green."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
