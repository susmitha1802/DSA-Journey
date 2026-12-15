class Solution:
    def runningSum(self,nums):
        s=0
        l=[]
        for i in range(len(nums)):
            s=s+nums[i]
            l.append(s)
        return l
     

      

    
        

        