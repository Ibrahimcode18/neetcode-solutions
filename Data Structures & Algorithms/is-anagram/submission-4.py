class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        frequency = {}

        for x in s:
            if x not in frequency:
                frequency[x] = 1
            else:
                frequency[x] += 1
        
        for y in t:
            if y not in frequency:
                return False
            if frequency[y] > 0:
                frequency[y] -= 1
            else:
                return False
        for char in frequency:
            if frequency[char] > 0:
                return False
        return True