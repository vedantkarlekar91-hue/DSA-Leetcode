class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        new_shift = []
        total = 0
        result = ""
        for i in range(len(shifts)-1,-1,-1):
            total += shifts[i]
            new_shift.append(total % 26)
        new_shift.reverse()
        
        for i in range(len(s)):
            asci = (ord(s[i]) + new_shift[i])
            if asci >122:
                asci = asci - 26
                result += chr(asci)
            else:
                result += chr(asci)
            asci = 0
        return result
