from collections import Counter
class Solution:
    def findDuplicates(self, arr: list[int]) -> list[int]:
        counts = Counter(arr)
        return [num for num, count in counts.items() if count == 2]