class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        # solution 1
        # output = defaultdict(int)

        # for n in nums:
        #     output[n] += 1
        
        # for n, c in output.items():
        #     if c > len(nums) // 2:
        #         return n
        
        # solution 2
        count, prev = 0, None
        for n in nums:
            if count == 0:
                prev = n
            count += (1 if prev == n else -1)

        return prev