from pathlib import Path

# Burnt-rice rescue, exactly three steps. Scrape, rinse, then
# fry it as smoky egg rice so the burn becomes the flavor.
# Each step has a concrete action and a time or cue, unlike a
# bread-slice deodorizing trick, which hides the smell instead
# of turning the rescued rice into a better dish than planned.
LINE = (
    "1. Scrape off the black layer, keep the rest. "
    "2. Rinse 10 seconds under hot water, drain well. "
    "3. Fry with egg, soy and scallion; call it smoky."
)


def main() -> None:
    if not 1 <= len(LINE) <= 300:
        raise ValueError("card must fit the cap")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("one trimmed card")
    for marker in ("1. ", "2. ", "3. "):
        if marker not in LINE:
            raise ValueError("exactly three numbered steps")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
