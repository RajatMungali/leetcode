class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        t, w = sorted(s1), len(s1)
        return any(t == sorted(s2[i:i+w]) for i in range(len(s2)))