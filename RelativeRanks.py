class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        b=sorted(score,reverse=True)
        d={}
        for i in range(len(b)):
            if i==0:
                d[b[i]]="Gold Medal"
            elif i==1:
                 d[b[i]]="Silver Medal"
            elif i==2:
                 d[b[i]]="Bronze Medal" 
            else:
                d[b[i]]=str(i+1)
        a=[]
        for i in range(len(score)):
            a.append(d[score[i]])
        return a 
