import itertools

def solve_cryptarithm(words, result):
    """
    Brute force cryptarithmetic solver.
    words: list of addend words, e.g. ["SEND","MORE"]
    result: result word, e.g. "MONEY"
    """

    letters = sorted(set("".join(words) + result))
    if len(letters) > 10:
        raise ValueError("Too many unique letters (>10), not solvable with digits 0–9")

    # leading letters cannot be zero
    leading = set(w[0] for w in words + [result])

    for perm in itertools.permutations("0123456789", len(letters)):
        mapping = dict(zip(letters, perm))

        # skip if a leading letter is zero
        if any(mapping[ch] == "0" for ch in leading):
            continue

        # convert words to numbers
        def word_to_num(w):
            return int("".join(mapping[ch] for ch in w))

        nums = [word_to_num(w) for w in words]
        res = word_to_num(result)

        if sum(nums) == res:
            return {ch: int(d) for ch, d in mapping.items()}

    return None
