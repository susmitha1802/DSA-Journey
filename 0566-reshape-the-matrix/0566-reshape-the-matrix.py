class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        if len(mat)*len(mat[0])!=r*c:
            return mat
        l=[]
        res=[]
        for i in range(len(mat)):
            for j in range(len(mat[i])):
                l.append(mat[i][j])
        index=0
        for i in range(r):
            r=[]
            for j in range(c):
                r.append(l[index])
                index+=1
            res.append(r)
        return res