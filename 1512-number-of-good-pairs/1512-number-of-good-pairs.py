class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        s = defaultdict(int)
        pairs = 0
        
        for num in nums:
            pairs += s[num]
            s[num] += 1
            
        return pairs