from typing import List
class Implications:
    def __init__(self, LHS, RHS):
        self.LHS = LHS
        self.RHS = RHS

if __name__ == "__main__":
    bucket:List[Implications] = []
    bucket.append(Implications(["A", "B"], ["L"]))
    bucket.append(Implications(["A", "P"], ["L"]))
    bucket.append(Implications(["B", "L"], ["M"]))
    bucket.append(Implications(["L", "M"], ["P"]))
    bucket.append(Implications(["P"], ["Q"]))

    facts = ["A", "B"]
    END_FACT = "Q"

    while END_FACT not in facts:
        for clause in bucket:
            if all(l in facts for l in clause.LHS):
                facts.extend(clause.RHS)
    print("Resolved q")