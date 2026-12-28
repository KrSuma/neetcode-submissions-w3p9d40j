class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        def swap(i, j):
            nums[i], nums[j] = nums[j], nums[i]

        i, j = 0, len(nums) - 1
        m = 0

        while m <= j:
            if nums[m] == 0:
                swap(i, m)
                i += 1
            elif nums[m] == 2:
                swap(m, j)
                j -= 1
                m -= 1
            m += 1
        
        
            