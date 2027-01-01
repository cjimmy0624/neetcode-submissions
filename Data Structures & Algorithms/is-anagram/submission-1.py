class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): 
            return False

        dict1 = {}
        dict2 = {}
        for i in range(len(s)):
            if dict1.get(s[i]) is None:
                dict1[s[i]] = 1
            else:
                dict1[s[i]] = dict1.get(s[i]) + 1
            if dict2.get(t[i]) is None:
                dict2[t[i]] = 1
            else:
                dict2[t[i]] = dict2.get(t[i]) + 1
        return dict1 == dict2
        