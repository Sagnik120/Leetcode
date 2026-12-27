class Solution:
    def subset(self,nums,indx,ds,ans):
        if indx==len(nums):
            ans.append(ds.copy())
            return
        ds.append(nums[indx])
        self.subset(nums,indx+1,ds,ans)
        ds.pop()
        self.subset(nums,indx+1,ds,ans)
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ds=[]
        ans=[]
        self.subset(nums,0,ds,ans)
        return ans

        