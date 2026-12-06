import pytest

from textkit import slugify, title_case, truncate, word_count, wrap_text


def test_slugify_basic():
    assert slugify("Hello World") == "hello-world"


def test_slugify_punctuation_and_spaces():
    assert slugify("  Hello,   World!  ") == "hello-world"


def test_slugify_digits():
    assert slugify("Release 2 Notes") == "release-2-notes"


def test_slugify_empty():
    assert slugify("") == ""


def test_truncate_short_text_unchanged():
    assert truncate("hello", 10) == "hello"


def test_truncate_exact_fit_unchanged():
    assert truncate("hello", 5) == "hello"


def test_truncate_adds_suffix_within_limit():
    assert truncate("hello world", 8) == "hello..."
    assert len(truncate("hello world", 8)) == 8


def test_truncate_custom_suffix():
    assert truncate("hello world", 7, suffix="~") == "hello ~"


def test_truncate_rejects_tiny_limit():
    with pytest.raises(ValueError):
        truncate("hello world", 2)


def test_word_count():
    assert word_count("one two  three") == 3
    assert word_count("") == 0


def test_title_case_keeps_small_words_lowercase():
    assert title_case("the lord of the rings") == "The Lord of the Rings"


def test_title_case_first_word_always_capital():
    assert title_case("a tale of two cities") == "A Tale of Two Cities"


def test_wrap_text_basic():
    assert wrap_text("the quick brown fox jumps", 10) == ["the quick", "brown fox", "jumps"]


def test_wrap_text_exact_width_line():
    assert wrap_text("abcd efgh", 9) == ["abcd efgh"]


def test_wrap_text_long_word_gets_own_line():
    assert wrap_text("a extraordinarily b", 5) == ["a", "extraordinarily", "b"]


def test_wrap_text_rejects_bad_width():
    with pytest.raises(ValueError):
        wrap_text("hello", 0)
