"""Write one deterministic fried rice recipe using only the standard library."""

import os


TEXT = """Miso-butter mushroom fried rice (1 bowl)
Ingredients: 300g refrigerated cooked rice; 80g cubed smoked tofu; 60g sliced mushrooms; 40g thawed, dried peas; 50g beaten egg; 5g chopped garlic; 15g sliced spring onion; 1tbsp oil; 10g butter.
Sauce: mix 1/2tbsp soy sauce, 1/2tbsp white miso, 1tbsp lemon juice.
1. Separate rice clumps. Preheat 28cm frying pan: medium-high, 1min. Add oil.
2. Brown mushrooms: high, 3min. Add tofu: high, 2min.
3. Add garlic/onion: medium, 30sec. Push aside; scramble egg until set: medium, 45sec.
4. Add rice/peas: high, 3min; leave untouched first 1min, then stir until steaming throughout.
5. Stir through sauce/butter: medium, 30sec. Serve immediately.
Variations: 1) Replace tofu: 80g cooked prawns. 2) Replace peas: 40g squeezed-dry kimchi.
Tips: 1) Spread rice thin; refrigerate within 1h; use within 24h. 2) Pat vegetables/tofu dry; moisture steams grains. 3) Cook one batch; undisturbed browning adds smoky edges.
"""


def main():
    text = TEXT
    assert 1 <= len(text) <= 1000
    assert text.strip()
    assert "http" not in text.lower() and "www." not in text.lower()
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as output:
        output.write(text)


if __name__ == "__main__":
    main()
