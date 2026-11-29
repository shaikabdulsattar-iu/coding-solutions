class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        s = set(nums)
        for i in nums:
            rev = int(str(i)[::-1])
            if rev not in s:
                return i
        return -1        
        