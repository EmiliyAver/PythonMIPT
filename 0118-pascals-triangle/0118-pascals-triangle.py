class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        triangle=[]
        for i in range (numRows):
            st= [1]*(i+1)
            for j in range(1, i):
                st[j] = triangle[i-1][j-1] + triangle[i-1][j]
            triangle.append(st)
        return triangle