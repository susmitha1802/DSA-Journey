class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        res=[]
        r=len(matrix)
        c=len(matrix[0])
        for i in range(c):
            row=[]
            for j in range(r):
                row.append(matrix[j][i])
            res.append(row)
        return res