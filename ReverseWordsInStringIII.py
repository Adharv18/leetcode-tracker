class Solution:
    def reverseWords(self, s: str) -> str:
        ans = ""
        word = ""
        i = 0
        while i<len(s):
            if s[i] != " ":
                word += s[i]
            else:
                word = word[::-1]
                ans = ans + " " + word
                word = ""
            i += 1
        word = word[::-1]
        ans = ans + " " + word
        return ans.strip()
        
        
        
