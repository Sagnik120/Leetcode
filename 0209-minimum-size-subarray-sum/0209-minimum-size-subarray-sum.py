class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        low=0
        high=0
        s=0
        ans=float("inf")
        while high<len(nums):
            s+=nums[high]
            while low<=high and s>=target:
                ans=min(ans,high-low+1)
                s-=nums[low]
                low+=1
            if ans==1:
                break
            high+=1
        return 0 if ans==float("inf") else ans
        