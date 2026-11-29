class Solution:
    def countOfElements(self, x, arr):
        l = []
        for i in arr:
            if i <= x:
                l.append(i)
        return len(l)            
        # code here

