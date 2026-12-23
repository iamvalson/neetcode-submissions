class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        words = {}

        if len(s) != len(t):
            return False

        for c in s:
            if c in words:
                words[c] += 1
            else:
                words[c] = 1
        

        for c in t:
            if c not in words:
                return False
            elif words[c] == 0:
                return False
            else:
                words[c] -= 1
        return True