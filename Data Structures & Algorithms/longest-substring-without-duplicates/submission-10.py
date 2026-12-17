class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hs = {}
        left = 0
        res = 0
        for right in range(len(s)):
            hs[s[right]] = hs.get(s[right], 0) + 1
            while hs[s[right]] > 1:
                hs[s[left]] -= 1
                left += 1
            
            res = max(res, right - left + 1)
        
        return res