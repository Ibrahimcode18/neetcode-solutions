class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        new_s = ""

        for x in s:
            if x.isalnum():
                new_s += x.lower()
        return new_s == new_s[::-1]