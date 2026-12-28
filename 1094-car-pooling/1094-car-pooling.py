class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        ans=[0]*1001
        for p,f,t in trips:
            ans[f]+=p
            ans[t]-=p
        sum=0
        for i in ans:
            sum=sum+i
            if sum>capacity:
                return False
        return True
