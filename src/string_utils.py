def reverse_words(sentence: str) -> str:
    """Reverse the order of words in a sentence."""
    words = sentence.split()
    return " ".join(words)  # BUG: does not reverse anything


def is_palindrome(s: str) -> bool:
    """Check whether a string reads the same forwards and backwards."""
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned  # BUG: always True, should compare to reversed
