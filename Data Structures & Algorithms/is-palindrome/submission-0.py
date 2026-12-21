class Solution:
    def isPalindrome(self, s: str) -> bool:
        if not len(s):
            return False
        pro_s = "".join([c.lower() for c in s if c.isalnum()])       
        return pro_s == pro_s[::-1]
