"""A small, weighted spam-detector that can run interactively or from the CLI."""

import argparse
import re
from pathlib import Path
from typing import Dict, Iterable, Optional


DEFAULT_THRESHOLD = 3

SPAM_INDICATORS: Dict[str, int] = {
    "free": 1,
    "win": 1,
    "winner": 2,
    "cash": 1,
    "prize": 2,
    "click here": 2,
    "subscribe": 1,
    "buy now": 2,
    "limited time offer": 3,
    "urgent": 2,
    "act now": 2,
    "congratulations": 2,
    "exclusive deal": 2,
    "risk-free": 2,
    "guaranteed": 2,
    "no obligation": 2,
}


def normalize_text(text: str) -> str:
    """Normalize case and punctuation to make matching consistent."""
    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def contains_phrase(text: str, phrase: str) -> bool:
    """Return True when normalized text contains the phrase as whole words."""
    normalized_phrase = normalize_text(phrase)
    words = [re.escape(word) for word in normalized_phrase.split()]
    pattern = r"\b" + r"\s+".join(words) + r"\b"
    return re.search(pattern, text) is not None


def calculate_spam_score(
    message: str, indicators: Optional[Dict[str, int]] = None
) -> int:
    """Calculate a weighted spam score for a message."""
    indicators = SPAM_INDICATORS if indicators is None else indicators
    normalized_message = normalize_text(message)
    return sum(
        weight
        for phrase, weight in indicators.items()
        if contains_phrase(normalized_message, phrase)
    )


def classify_score(score: int, threshold: int = DEFAULT_THRESHOLD) -> str:
    """Classify a score as spam, possibly spam, or not spam."""
    if score >= threshold:
        return "Spam"
    if score > 0:
        return "Possibly spam"
    return "Not spam"


def analyze_message(
    message: str, threshold: int = DEFAULT_THRESHOLD
) -> tuple[str, int]:
    """Return the classification and weighted score for a message."""
    score = calculate_spam_score(message)
    return classify_score(score, threshold), score


def print_result(message: str, threshold: int = DEFAULT_THRESHOLD) -> None:
    """Analyze and display one message."""
    classification, score = analyze_message(message, threshold)
    print(f"{classification}.")
    print(f"Spam score: {score} (Threshold: {threshold})")


def interactive_mode(threshold: int = DEFAULT_THRESHOLD) -> None:
    """Run repeated prompts until the user enters exit."""
    while True:
        user_input = input("Enter your message: ").strip()
        if normalize_text(user_input) == "exit":
            print("Exiting the spam detector.")
            break
        if not user_input:
            print("Please enter a non-empty message.")
            continue
        print_result(user_input, threshold)


def read_message_file(path: Path) -> str:
    """Read a message from a UTF-8 text file."""
    try:
        return path.read_text(encoding="utf-8")
    except OSError as error:
        raise ValueError(f"Could not read '{path}': {error}") from error


def build_parser() -> argparse.ArgumentParser:
    """Create command-line arguments for the detector."""
    parser = argparse.ArgumentParser(description="Detect possible spam in text.")
    parser.add_argument(
        "--threshold",
        type=int,
        default=DEFAULT_THRESHOLD,
        help=f"score required for a Spam classification (default: {DEFAULT_THRESHOLD})",
    )
    input_group = parser.add_mutually_exclusive_group()
    input_group.add_argument("--message", help="analyze one text message")
    input_group.add_argument("--file", type=Path, help="analyze text from a UTF-8 file")
    return parser


def main(argv: Optional[Iterable[str]] = None) -> int:
    """Parse arguments and run the selected detector mode."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.threshold < 1:
        parser.error("--threshold must be at least 1")

    if args.message is not None:
        if not args.message.strip():
            parser.error("--message cannot be empty")
        print_result(args.message, args.threshold)
        return 0

    if args.file is not None:
        try:
            print_result(read_message_file(args.file), args.threshold)
        except ValueError as error:
            parser.error(str(error))
        return 0

    interactive_mode(args.threshold)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
