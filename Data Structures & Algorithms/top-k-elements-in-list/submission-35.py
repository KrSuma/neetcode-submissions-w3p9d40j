class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # we first count how many distinct numbers are in the list
        count = defaultdict(int)
        for n in nums:
            count[n] += 1
        
        # then we count the freq of the numbers
        freq = [[] for i in range(len(nums) + 1)]
        for n, c in count.items():
            freq[c].append(n)

        # then from the end of the freq list, take the element out
        res = []
        for i in range(len(freq) -1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res