class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps=0
        farth=0
        curen=0

        for i in range(len(nums)-1):
            farth=max(farth,nums[i]+i)

            if i==curen:
                jumps+=1
                curen=farth
        
        return jumps