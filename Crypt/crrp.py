from itertools import permutations


def solve(word1, word2, result):
    letters = [ ch for ch in word1+word2+result ]
    letters = list(set(letters))
    
    leading = [ word1[0], word2[0], result[0] ]

    for perm in permutations("0123456789", len(letters)):
        mapping = dict(zip(letters, perm))
        VALID = True
        for leads in leading:
            if mapping[leads] == "0":
                VALID = False
        if not VALID:
            continue
        def get_number(word, mapping):
            num = ""
            for ch in word:
                num += mapping[ch]
            return int(num)
        
        num1 = get_number(word1, mapping)
        num2 = get_number(word2, mapping)
        num3 = get_number(result, mapping)

        if num1 + num2 == num3:
            return (num1, num2, num3), mapping

print(solve("SEND", "MORE", "MONEY"))