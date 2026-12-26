def replace_char_at(s: str, index: int, ch: str) -> str:

    res = ""

    if (index >= len(s) or index < -len(s)):
        return s

    if index < 0:
        index += len(s)
    return s[:index] + ch + s[index+1:]
    pass
    """
    Return a new string equal to `s` with the character at
    position `index` replaced by `ch`. `index` may be negative.
    `ch` may be any string, not necessarily one character long.

    If `index` is out of range (index >= len(s) or
    index < -len(s)), return `s` unchanged.
    Do not use the replace() method.

    Example: replace_char_at("hello", 0, "J") -> "Jello"
    """
    pass


def insert_at(s: str, index: int, text: str) -> str:

    res = ""
    if index < 0:
        index = max(0, index + len(s))

    if index >= len(s):
        index = len(s)

    res = s[:index] + text + s[index:]
    return res 
    pass
    """
    Return a new string with `text` inserted before position
    `index`. Slice semantics apply: an `index` at or beyond
    len(s) appends, and a negative `index` counts from the end
    (clamped at the start of the string).

    Examples:
      insert_at("abc", 1, "X")   -> "aXbc"
      insert_at("abc", -1, "X")  -> "abXc"
      insert_at("abc", 99, "X")  -> "abcX"
    """
    pass


def join_with_separator(parts: list[str], sep: str) -> str:

    if len(parts) == 0:
        return ""

    final = ""
    for i in range(len(parts)):
        if i == 0:
            final += parts[i]
        else:
            final += sep + parts[i]
    return final 
    pass
    """
    `parts` is a list of strings. Build and return one string
    containing every element of `parts`, with `sep` placed
    between consecutive elements (not before the first, not
    after the last). Use a for loop with + / += only. Do not
    use the join() method.

    An empty `parts` returns "".
    Example: join_with_separator(["a", "b", "c"], "-") -> "a-b-c"
    """


def repeat_text(s: str, n: int) -> str:

    if n <= 0:
        return ""
    else:
        final = s * n
    return final
    pass
    """
    Return `s` repeated `n` times using the * operator.
    If n <= 0, return "".
    """



def total_chars_copied(n: int, piece_length: int) -> int:

    if n <= 0:
        return 0

    final = piece_length * (n * (n+1) // 2)
    return final
    pass
    """
    Model of repeated concatenation. A string starts empty.
    For each of `n` steps, one piece of length `piece_length`
    is appended, and the step writes every character of the
    NEW string (previous content plus the piece).

    Return the total number of characters written across all
    n steps: piece_length * (1 + 2 + ... + n).
    If n <= 0, return 0.

    Example: total_chars_copied(3, 2) -> 2 + 4 + 6 = 12
    """
