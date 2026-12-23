from collections import Counter
class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        ans = ""
        countOfChar = Counter(chars)
        for word in words:
            countOfWord = Counter(word)
            flag = True
            for i in countOfWord:
                if i in countOfChar and countOfWord[i] > countOfChar[i] or i not in countOfChar:
                    flag = False
            if flag == True:
                ans += word
        return len(ans)
        
