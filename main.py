"""Your Wallet the Day After Payday: One Honest Line.

Three candidate lines were drafted for this entry, each in the wallet's
own voice and each naming the exact bills that emptied it:

1. The landlord line - funny, but the Steam sale is a stock detail and
   the numbers never quite add up to the $37.12 left behind.
2. The itemized line - paired receipt numbers ($3,120 in, $2,964 out,
   $156 left) that actually reconcile, closed with a verdict.
3. The unfolded-receipt line - a strong closing image, but the card
   payment does most of the work and the collapse feels slower.

Candidate 2 wins on specificity and on landing in one read: every
dollar is accounted for, and "itemized" turns being broke into an
audit the wallet never asked for. The scores below record that call.
"""

from pathlib import Path

# (line, humour, specificity, relatability) - scored out of ten each.
CANDIDATES = [
    (
        "Yesterday I held $2,847 and felt like a landlord; today rent "
        "took $1,400, the Steam sale took $89, and I am a $37.12 wallet "
        "asking if bus fare counts as dinner.",
        8,
        7,
        8,
    ),
    (
        "I held $3,120 on Friday; by Saturday $950 rent, $412 car "
        "payment, $86 'small' sushi and $1,516 in autopays I forgot "
        "I agreed to left me $156 — I'm not empty, I'm itemized.",
        9,
        10,
        9,
    ),
    (
        "Payday put $1,980 in me; a day later $612 rent, $740 to the "
        "card I swore was 'basically paid off' and $58 delivery left "
        "$14 and a receipt I'm afraid to unfold.",
        8,
        8,
        9,
    ),
]

MAX_CHARS = 200


def choose_line() -> str:
    """Return the strongest candidate by total judge-criteria score."""
    best_line, *_scores = max(
        CANDIDATES, key=lambda candidate: sum(candidate[1:])
    )
    if not 1 <= len(best_line) <= MAX_CHARS:
        raise ValueError(f"line is {len(best_line)} chars, limit {MAX_CHARS}")
    return best_line


def main() -> None:
    line = choose_line()
    output_dir = Path("/output")
    # The grader provides /output; never create or chmod it ourselves.
    # Locally, where it does not exist, fall back beside this file so
    # the entry can still be smoke-tested.
    target = output_dir / "entry.txt" if output_dir.is_dir() else Path("entry.txt")
    target.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
