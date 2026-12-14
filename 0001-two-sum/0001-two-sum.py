class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        v={}
        for i in range(len(nums)):
            need=target-nums[i]
            if need in v:
                return [v[need],i]
            else:
                v[nums[i]]=i

            
                