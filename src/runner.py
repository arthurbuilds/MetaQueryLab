"""CLI entry for spool-style MetaQuery snippets."""
from __future__ import annotations

import argparse
import json
import textwrap

from metaquerylab import build_prompt, random_outline


def main() -> None:
    parser = argparse.ArgumentParser(description="Sketch a MetaQuery outline.")
    parser.add_argument("--samples", "-s", type=int, default=3, help="How many samples to emit")
    parser.add_argument("--style", "-y", help="Lock the style to this value")
    parser.add_argument("--dump", "-d", action="store_true", help="Dump JSON for further editing")
    args = parser.parse_args()

    for idx in range(args.samples):
        combo = random_outline()
        if args.style:
            combo["style"] = args.style
        prompt = build_prompt(
            intents=[combo["intent"]],
            subjects=[combo["subject"]],
            filters=[combo["filter"]],
            style=combo["style"],
        )
        if args.dump:
            print(json.dumps({"seed": idx, "outline": combo, "prompt": prompt}, indent=2))
        else:
            print(f"Sample #{idx+1}: {prompt}")


if __name__ == "__main__":
    main()
