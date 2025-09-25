from typing import *
class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = [] 
        cur = []
        def DFS(i):
            if i >= len(s):
                res.append(cur.copy())
                return
            
            # generate the substrings starting at index i

            for k in range(i+1, len(s) + 1):
                subStr = s[i: k]
                print(i, subStr, cur)
                if subStr == subStr[::-1]:
                    cur.append(subStr)
                    DFS(i+len(subStr))
                    cur.pop()
        DFS(0)
        return res

print(Solution().partition("aab"))