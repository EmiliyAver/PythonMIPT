class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        r1 = set("qwertyuiop")
        r2 = set("asdfghjkl")
        r3 = set("zxcvbnm")
        
        result = []
        for word in words:
            letters = set(word.lower())
            if letters <= r1 or letters <= r2 or letters <= r3:
                result.append(word)
                
        return result
        