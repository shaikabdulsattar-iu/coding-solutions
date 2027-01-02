from collections import Counter
class Solution:
    def scoresSum(self, nums: list[int]) -> int:
        def switched(n):
            l = []
            while n > 0:
                dig = n % 10
                l.append(dig)
                n = n//10
            count = Counter(l)
            score = 0
            for i,j in count.items():
                if j >= 2:
                    score += i * j
            return score        
        total = 0        
        for i in nums:
            total += switched(i)
        return total    
            
        