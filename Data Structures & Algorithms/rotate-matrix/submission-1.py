class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        for i in range(n):
            for j in range(i+1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        
        for row in range(n):
            l, r = 0, n-1 
            while l < r:
                matrix[row][l], matrix[row][r] = matrix[row][r], matrix[row][l]
                l +=1
                r -=1

        """ Counter clockwise
        top, bottom = 0, n -1
        while top < bottom:
            matrix[top], matrix[bottom] = matrix[bottom], matrix[top]
            top +=1
            bottom -=1
        """
        return None