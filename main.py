"""Command-line interface for the policy answer checker."""
import argparse
from pathlib import Path

from checker import check_answer

DEMO = [
    ("Customers can return unused products within 30 days of delivery. Refunds are processed within 5 business days after the returned product is received.",
     "Customers can return unused products within 30 days of delivery."),
    ("Customers can return unused products within 30 days of delivery.",
     "Customers can return products within 60 days and receive a full refund without returning the product."),
    ("Customers can return unused products within 30 days of delivery. Refunds are processed within 5 business days after the returned product is received.",
     "Customers can return unused products within 30 days, and the company will also pay for return shipping."),
]


def display(result: dict) -> None:
    """Print claim-level decisions and totals."""
    for item in result["claims"]:
        print(f"Claim: {item['claim']}\nVerdict: {item['verdict']}")
        print(f"Explanation: {item['explanation']}")
        if item["evidence"]:
            print(f"Evidence: {item['evidence']}")
        print()
    print("Summary:", ", ".join(f"{k}={v}" for k, v in result["summary"].items()))
    print("Overall:", result["overall_verdict"])


def main() -> None:
    """Read input files or run the built-in examples."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path)
    parser.add_argument("--answer", type=Path)
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()
    if args.demo:
        if args.reference or args.answer:
            parser.error("--demo cannot be combined with file arguments")
        for i, (reference, answer) in enumerate(DEMO, 1):
            print(f"\nCase {i}")
            display(check_answer(reference, answer))
        return
    if not args.reference or not args.answer:
        parser.error("provide both --reference and --answer, or --demo")
    try:
        reference = args.reference.read_text(encoding="utf-8")
        answer = args.answer.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    if not reference.strip() or not answer.strip():
        parser.error("reference and answer files must contain text")
    display(check_answer(reference, answer))


if __name__ == "__main__":
    main()
