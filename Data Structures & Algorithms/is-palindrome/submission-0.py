import re
import math

class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_str = re.sub(r"[^a-zA-Z0-9]", "", s.lower().replace(" ", ""))

        for l in range(math.floor(len(clean_str)/2)):
            if clean_str[l] != clean_str[-l-1]:
                return False
        return True