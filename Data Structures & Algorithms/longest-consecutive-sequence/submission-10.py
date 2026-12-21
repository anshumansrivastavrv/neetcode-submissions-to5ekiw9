class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset=set(nums)
        l=0

        for num in numset:
            if (num-1) not in numset:
                le=1
                while (num+le) in numset:
                    le+=1
                l=max(le,l)

        return l