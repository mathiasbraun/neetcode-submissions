class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        # i: position of top left element in matrix[i][i]
        # k: number of rows of submatrix
        # l: number of columns of submatrix
        def returnShell(i: int, k: int, l: int) -> List[int]:
            if k == 0 or l == 0:
                return []
            
            output = []

            if k == 1:
                return matrix[i][i:i + l]

            if l == 1:
                for a in range(k):
                    output.append(matrix[i + a][i])
                return output
            
            for b in range(l - 1):
                output.append(matrix[i][i + b])
            for a in range(k - 1):
                output.append(matrix[i + a][i + l - 1])
            for b in range(l - 1):
                output.append(matrix[i + k - 1][i + l - 1 - b])
            for a in range(k - 1):
                output.append(matrix[i + k - 1 - a][i])

            return output
        
        m, n = len(matrix), len(matrix[0])
        o = -1
        result = []
        while m > 0 and n > 0:
            o += 1
            result = result + returnShell(o, m, n)
            m -= 2
            n -= 2
        
        return result