from itertools import permutations

def solve_cryptarithmetic(
    word1: str,
    word2: str,
    result: str
):
    letters = set()
    for ch in word1+word2+result:
        letters.add(ch)
    letters = list(letters)
    first_letters = [word1[0], word2[0], result[0]]

    for iter in permutations("0123456789", len(letters)):
        mapping = {}
        for i in range(len(letters)):
            mapping[letters[i]] = iter[i]
        FLAG = 0
        for starts in first_letters:
            if mapping[starts] == "0":
                FLAG = 1
        if FLAG:
            continue
        op1 = "".join(mapping[ch] for ch in word1)
        op2 = "".join(mapping[ch] for ch in word2)
        result_2 = "".join(mapping[ch] for ch in result)
        if int(op1) + int(op2) == int(result_2):
            print(mapping)
            print(op1 , ' + ', op2, ' = ', result_2)
            break
if __name__ == "__main__":
    solve_cryptarithmetic("SEND", "MORE", "MONEY")
    