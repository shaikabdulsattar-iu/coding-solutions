class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        childrens = numChildren + 1
        x = (childrens + 7) // 8
        y = (numAdults + childrens + 11) // 12
        bags =  min(x,y)
        return (bags - 1) * 5
        