class Solution:
    def reverseWords(self, s: str) -> str:
        result = ""
        for word in s:
            result += " ".join(s.split()[::-1])
            return result