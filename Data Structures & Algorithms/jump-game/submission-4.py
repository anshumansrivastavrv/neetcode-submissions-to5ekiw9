class Solution:
    def canJump(self, nums: List[int]) -> bool:
        maxr=0

        for i in range(0,len(nums)):
            if i>maxr:return False

            maxr=max(maxr,nums[i]+i)

        return True