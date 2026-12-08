class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        odd_alpha = ['a','c','e','g']
        even_alpha = ['b','d','f','h']
        if coordinates[0] in odd_alpha and int(coordinates[1]) % 2 != 0:
            return False
        elif coordinates[0] in odd_alpha and int(coordinates[1]) % 2 == 0:
            return True
        elif coordinates[0] in even_alpha and int(coordinates[1]) % 2 != 0:
            return True
        else:
            return False