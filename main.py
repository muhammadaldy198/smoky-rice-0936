from pathlib import Path

# Burnt-rice rescue, receipt-chain format-meta. The burnt
# layer is sold as smoky flavoring with a receipt, so the
# rescue collects an order guests already ate. Actor cook,
# victim guests, consequence receipt #8841 paid.
LINE = (
    "1. Scrape the black layer into a bowl, call it smoky. "
    "2. Rinse the rest 10 seconds, drain well. "
    "3. Fry with egg and soy, serve with receipt #8841."
)


def main() -> None:
    if not 1 <= len(LINE) <= 300:
        raise ValueError("card must fit the cap")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("one trimmed card")
    for marker in ("1. ", "2. ", "3. "):
        if marker not in LINE:
            raise ValueError("exactly three numbered steps")
    if "receipt" not in LINE:
        raise ValueError("the receipt is the joke")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
