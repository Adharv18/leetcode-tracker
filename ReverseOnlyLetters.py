class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        ss = list(s)
        i = 0
        j = len(s)-1
        while i <= j:
            i_letter_or_not = (chr(65)<=ss[i]<=chr(90) or chr(97)<=ss[i]<=chr(122)) 
            j_letter_or_not =  (chr(65)<=ss[j]<=chr(90) or chr(97)<=ss[j]<=chr(122))
            if i_letter_or_not and j_letter_or_not:
                ss[i],ss[j] = ss[j],ss[i]
                i += 1
                j -= 1
            elif not i_letter_or_not:
                i += 1
            elif not j_letter_or_not:
                j -= 1
        return "".join(ss)
