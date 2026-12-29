class Solution:
    def toHex(self, num: int) -> str:
        if(num > 0):
            return hex(num)[2:]
        elif(num <= 0):
            return hex(num & 0xffffffff)[2:]