import os

RECIPE = """Dorm-Raid Power Scramble — ~45g protein, ~$2.50, 10 minutes

Ingredients (1 serving):
- 2 eggs
- 40g cheddar, grated
- 2 slices bread
- 150g Greek yogurt
- 1 tsp butter or oil, salt and pepper

Steps:
1. Beat the eggs with a pinch of salt.
2. Melt butter in a pan over medium heat, pour in the eggs and stir until just set, then fold in the cheddar.
3. Toast the bread while the eggs finish.
4. Serve the scramble on toast with the yogurt on the side.

Protein: ~45g per serving (eggs 12g, cheddar 10g, bread 8g, yogurt 15g)."""

TEXT = RECIPE + "\n"
if not 1 <= len(TEXT) <= 1000:
    raise ValueError("entry outside the 1-1000 character gate")
for part in ("Ingredients", "Steps:", "1.", "2.", "3.", "4.", "Protein:"):
    if part not in TEXT:
        raise ValueError("recipe is missing its " + part + " part")

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
