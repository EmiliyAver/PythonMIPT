class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        counts = Counter(arr)
        frequencies = counts.values()
    
        return len(frequencies) == len(set(frequencies))