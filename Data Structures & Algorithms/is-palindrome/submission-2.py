import string

class Solution:
    def isPalindrome(self, s: str) -> bool:
        non_alpha_set = string.punctuation + string.whitespace
        new_s ="".join([char for char in s if char not in non_alpha_set ])
        return new_s[::-1].lower() == new_s.lower()