class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        s=0
        for i in range(len(nums)):
            maxi=nums[i]
            mini=nums[i]
            for j in range(i,len(nums)):
                if(nums[j]>maxi):
                    maxi=nums[j]
                if(nums[j])<mini:
                    mini=nums[j]
                s=s+(maxi-mini)
        return s
                
                