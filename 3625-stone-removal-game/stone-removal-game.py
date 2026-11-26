class Solution:
    def canAliceWin(self, n: int) -> bool:
        if n < 10:
            return False

        n -= 10

        alices_turn = False
        num_to_remove = 9
        while n:
            if n < num_to_remove:
                return not alices_turn
            n -= num_to_remove
            num_to_remove -= 1
            alices_turn = not alices_turn
        
        return not alices_turn
        