class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        l=""
        for i in words:
            l=l+i
            if(l==s):
                return True
            if(len(l)>len(s)):
                return False
        return False

