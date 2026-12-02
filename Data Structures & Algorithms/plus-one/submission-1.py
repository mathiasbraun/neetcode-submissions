class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        p = len(digits) - 1
        while p >= 0 and digits[p] == 9:
            digits[p] = 0
            p -= 1
        if p < 0:
            return [1] + digits
        digits[p] += 1
        return digits