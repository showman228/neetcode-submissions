class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        hs = {}
        for i in range(len(s)):
            hs[s[i]] = i

        res = []
        start = 0
        end = hs[s[0]]
        for i in range(len(s)):
            end = max(end, hs[s[i]])
            if i == end:
                res.append(end - start + 1)
                start = end + 1

        return res
            