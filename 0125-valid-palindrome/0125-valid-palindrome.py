class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = [letter.lower() for letter in s if letter.isalnum()]
        return cleaned == cleaned[::-1]