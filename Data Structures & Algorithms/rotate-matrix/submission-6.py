class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # Iterate through 'shells' s
        # Move corners first, then right of corners, etc.
        n = len(matrix)
        l = n + 1
        for s in range(0, n // 2):
            # Length of top row in current shell
            l -= 2
            for i in range(l):
                arr = [[s, s + i, matrix[s][s + i]],
                       [s + i, (n - 1 - s) % n, matrix[s + i][(n - 1 - s) % n]],
                       [(n - 1 - s) % n, (n - 1 - s - i) % n, matrix[(n - 1 - s) % n][(n - 1 - s - i) % n]],
                       [(n - 1 - s - i) % n, s, matrix[(n - 1 - s - i) % n][s]]]
                for j in range(4):
                    matrix[arr[j][0]][arr[j][1]] = arr[(j - 1) % 4][2]
        
        # Alternative solution: transpose, then revert each row