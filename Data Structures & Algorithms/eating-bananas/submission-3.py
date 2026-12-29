class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r=1,max(piles)
        ans=0

        def count(piles,k,h):
            hrs=0
            for pile in piles:
                hrs+=math.ceil(float(pile)/k)
            return hrs<=h

        while l<=r:
            mid=l+(r-l)//2

            if count(piles,mid,h):
                ans=mid
                r=mid-1
            else:
                l=mid+1
        return ans