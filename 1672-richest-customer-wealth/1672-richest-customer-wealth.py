class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        m=0
        for i in range(len(accounts)):
            m=max(m,sum(accounts[i]))
        return m