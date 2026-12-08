from collections import Counter
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows_hashset = {i:[] for i in range(9)}
        cols_hashset = {j:[] for j in range(9)}
        squares_hashset = {n:[] for n in range(9)}

        for i in range(9):
            for j in range(9):
                rows_hashset[i].append(board[i][j])
                cols_hashset[j].append(board[i][j])
                square_n = (i//3)*3 + j//3
                squares_hashset[square_n].append(board[i][j])

        for i in range(9):
            row_counter = Counter(rows_hashset[i])
            col_counter = Counter(cols_hashset[i])
            squares_counter = Counter(squares_hashset[i])
            del row_counter["."]
            del col_counter["."]
            del squares_counter["."]
            if any(x>1 for x in row_counter.values()) or \
               any(x>1 for x in col_counter.values()) or \
               any(x>1 for x in squares_counter.values()):
                return False
        return True
