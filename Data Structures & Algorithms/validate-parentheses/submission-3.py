class Solution:
    def isValid(self, s: str) -> bool:
        dct = {
            ")": "(",
            "}": "{",
            "]": "[",
            ">": "<"
        }

        sp = []
        for char in s:
            if char in ")}]>":
                if sp and sp[-1] == dct[char]:
                    sp.pop()
                else:
                    return False
            else:
                sp.append(char)

        return len(sp) == 0
