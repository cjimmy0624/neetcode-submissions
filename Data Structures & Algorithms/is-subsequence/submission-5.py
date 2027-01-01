class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i = 0                      # next letter of s to find
        for char in t:
            if i < len(s) and char == s[i]:
                i += 1
        return i == len(s)         # did we find them all?