import os

RECIPE = """Brown-Butter Miso Fried Rice
For 2: 400g cold cooked rice. Sauce: 1 tbsp white miso, 1 tbsp soy sauce, 1 tsp honey, 1 tsp rice vinegar. Protein: 150g prawns. Veg: 100g sweetcorn, 80g peas, 3 spring onions. Egg: 2 eggs. Aromatics: 2 garlic cloves, 1 tsp grated ginger. Fat: 40g butter.
1. High heat: melt butter 2 min until nutty-brown. Scramble eggs 30 sec; set aside.
2. Same pan, high: prawns 1 min per side; set aside.
3. High: corn 2 min until charred spots; garlic+ginger 20 sec. Add rice, spread flat, leave 1 min, toss 2 min.
4. Push rice aside; pour sauce on bare hot pan 10 sec, toss through. Fold egg, prawns, peas, spring onions 30 sec.
Variations: A swap prawns for crispy tofu + extra miso. B add 1 tsp chili crisp + lime zest.
Tips: 1 Cold, dry rice separates; warm rice steams soggy. 2 Cook in a thin layer on fierce heat for smoky edges. 3 Sauce hits hot metal first, never cold rice, so grains stay dry."""


def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
