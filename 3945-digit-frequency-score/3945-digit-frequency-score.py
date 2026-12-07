class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        freq = {}
        string = str(n)
        result = 0
        for i in range(len(string)):
            if string[i] in freq:
                freq[string[i]] += 1 
            else:
                freq[string[i]] = 1

        for key,value in freq.items():
            result += int(key) * value
        return result