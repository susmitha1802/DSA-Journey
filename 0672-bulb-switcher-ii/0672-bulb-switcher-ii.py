class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        b=[
            [0,1,2,3,4,5],
            [1,3,5],
            [0,2,4],
            [0,3]
        ]
        n=min(n,6)
        s=set()
        for i in range(2):
            for j in range(2):
                for k in range(2):
                    for l in range(2):
                        c=i+j+k+l
                        if c<=presses and (presses-c)%2==0:
                            bu=[1]*n
                            ch=[i,j,k,l]
                            for a in range(4):
                                if ch[a]==1:
                                    for d in b[a]:
                                        if d<n:
                                            bu[d]=1-bu[d]
                            s.add(tuple(bu))
        return len(s)