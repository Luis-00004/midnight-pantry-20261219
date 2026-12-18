#!/usr/bin/env python3
"""Midnight Pantry Rescue: White Bean & Tuna Lemon Smash Toast.

Writes one recipe card to /output/entry.txt (override with ENTRY_OUTPUT).
Standard library only.
"""
import os

ENTRY = """White Bean & Tuna Lemon Smash Toast (no cooking, 5 min)

Makes 2 loaded toasts.
240g canned white beans, drained (save 1 tbsp liquid)
145g canned tuna in oil, drained
1/2 lemon: zest + 1 tbsp juice
1 tbsp olive oil
1 small shallot, finely diced (about 30g)
1/2 tsp dried oregano, 1/4 tsp chili flakes
1/4 tsp fine salt, 1/4 tsp black pepper
2 thick slices bread, toasted

1. Mash beans coarsely with a fork - half crushed, half whole. Stir in salt, shallot, oregano.
2. Fold in tuna in big flakes; do not mash it.
3. Add lemon zest, juice, olive oil, chili, pepper. Toss once.
4. Pile onto hot toast, press lightly, eat at once.

Pro tip: Loosen with the reserved bean liquid, 1 tsp at a time, instead of mayo - it binds the smash, keeps it bright, and stops the toast going soggy.
No lemon? Use 2 tsp white-wine vinegar + an extra pinch of salt."""


def main() -> None:
    assert 600 <= len(ENTRY) <= 950, len(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
