class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        if num<0:
            return False
        if num<=1:
            return True
        l=1
        r=num
        while(l<=r):
            mid=l+(r-l)//2
            s=mid*mid
            if(s==num):
                return True
            if(s<num):
                l=mid+1
            else:
                r=mid-1
        return False