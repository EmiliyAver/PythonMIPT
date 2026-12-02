class Solution:
    def tictactoe(self, moves: list[list[int]]) -> str:
        grid = [['' for _ in range(3)] for _ in range(3)]
        
        for i, (row, col) in enumerate(moves):
            grid[row][col] = 'A' if i % 2 == 0 else 'B'
            
        def won(player: str) -> bool:
            for i in range(3):
                if all(grid[i][j] == player for j in range(3)):
                    return True
                if all(grid[j][i] == player for j in range(3)):
                    return True
            if grid[0][0] == player and grid[1][1] == player and grid[2][2] == player:
                return True
            if grid[0][2] == player and grid[1][1] == player and grid[2][0] == player:
                return True
            return False

        if won('A'):
            return 'A'
        if won('B'):
            return 'B'
            
        return 'Draw' if len(moves) == 9 else 'Pending'