"""Small text helpers."""
import re


def slugify(text: str) -> str:
    """Lowercase `text` and join its words with single hyphens: "Hello,  World!" -> "hello-world"."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    return "-".join(words)


def truncate(text: str, limit: int, suffix: str = "...") -> str:
    """Return `text` unchanged if it fits in `limit` characters, otherwise cut it so the result, suffix included, is `limit` long."""
    if limit < len(suffix):
        raise ValueError("limit is shorter than the suffix")
    if len(text) <= limit:
        return text
    return text[: limit - len(suffix)] + suffix


def word_count(text: str) -> int:
    """Number of whitespace-separated words."""
    return len(text.split())


def title_case(text: str) -> str:
    """Capitalise each word, but keep small words (a, an, the, of, in, on, and, or) lowercase unless they come first."""
    small = {"a", "an", "the", "of", "in", "on", "and", "or"}
    out = []
    for i, word in enumerate(text.split()):
        lower = word.lower()
        out.append(lower if i > 0 and lower in small else lower.capitalize())
    return " ".join(out)


def wrap_text(text: str, width: int) -> list[str]:
    """Greedy word wrap: no line is longer than `width` unless a single word is."""
    if width < 1:
        raise ValueError("width must be positive")
    lines: list[str] = []
    current = ""
    for word in text.split():
        if not current:
            current = word
        elif len(current) + 1 + len(word) <= width:
            current += " " + word
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines
