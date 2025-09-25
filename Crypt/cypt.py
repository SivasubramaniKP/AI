from itertools import permutations


def solveCryptArithmetic(words, result):
    letters = set( c for c in ("".join(words+[result])) )
    leadingLetters = [ words[0][0], words[1][0], result[0] ]
    if len(letters) > 9:
        raise Exception("INVALID INPUTS")
    for iter in permutations("0123456789", len(letters)):
        mapping = dict(zip(letters, iter))

        BREAK = 0
        for l in leadingLetters:
            if mapping[l] == '0':
                BREAK = 1
        if BREAK:
            continue

        operand1 = "".join( mapping[ch] for ch in words[0] )
        operand2 = "".join( mapping[ch] for ch in words[1] )     
        res = "".join( mapping[ch] for ch in result )
        if int(operand1) + int(operand2) == int(res):
            print(mapping)
            print(f"{operand1} + {operand2} = {res}")
            break
    print("NO SOLUTIONS")
if __name__ == "__main__":
    solveCryptArithmetic(["SEND", "MORE"], "MONEYasdasd")