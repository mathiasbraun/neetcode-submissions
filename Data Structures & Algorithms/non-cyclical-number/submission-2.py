class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        s = self.sumOfSquares(n)

        while s > 1:
            s = self.sumOfSquares(s)
            if s in seen:
                return False
            seen.add(s)

        return True


    def sumOfSquares(self, n: int) -> int:
        res = 0
        while n > 0:
            # divmod(n, 10) gives n // 10 and rest of that division:
            # n = divmod(n, 10)[0] * 10 + divmod(n, 10)[1]
            n, r = divmod(n, 10)
            res += r * r
        return res