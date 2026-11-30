class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        output = defaultdict(int)

        for n in nums:
            output[n] += 1
        
        for n, c in output.items():
            if c > len(nums) // 2:
                return n
        