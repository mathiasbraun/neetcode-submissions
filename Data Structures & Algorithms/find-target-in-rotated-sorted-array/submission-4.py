class Solution:
    def search(self, nums: List[int], target: int) -> int:
        ''' Trivial O(n) time, O(1) space solution
        for i, n in enumerate(nums):
            if n == target:
                return i
        
        return -1'''

        # Solution O(log n) time, O(1) space
        l, r = 0, len(nums) - 1

        while l + 1 < r:
            m = (l + r) // 2

            if nums[m] == target:
                return m
            
            if nums[l] <= nums[m]:
                if nums[m] <= nums[r]:
                    if target > nums[m]:
                        l = m + 1
                    else:
                        r = m - 1
                else:
                    if target >= nums[l] and target < nums[m]:
                        r = m - 1
                    else:
                        l = m + 1

            elif nums[l] > nums[m] and nums[m] <= nums[r]:
                if target > nums[m] and target <= nums[r]:
                    l = m + 1
                else:
                    r = m - 1

        if nums[l] == target:
            return l
        elif nums[r] == target:
            return r
        else:
            return -1