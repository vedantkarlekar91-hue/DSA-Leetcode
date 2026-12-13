class Solution:
    def replaceDigits(self, s: str) -> str:
        result = ""
        j= 0
        for i in range(0,len(s)-1,2):
            shift = ord(s[i]) + int(s[i+1])
            char = chr(shift)
            
            new = s[j] + char
            result += new
            j += 2
        if len(s) == len(result):
            return result
        else:
            return result + s[len(s)-1]