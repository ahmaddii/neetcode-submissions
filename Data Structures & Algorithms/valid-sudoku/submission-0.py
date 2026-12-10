class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = collections.defaultdict(set) # create each col set 
        rows = collections.defaultdict(set) # create each row set
        squares = collections.defaultdict(set) # also 3*3 grid set

        for r in range(9):  # outer for row
            for c in range(9): # inner for col check

                if board[r][c] == ".": # ager empty to skip 
                    continue
                    
                if (board[r][c] in rows[r] or # if its in row set
                    board[r][c] in cols[c] or # if its in col set
                    board[r][c] in squares[(r//3,c//3)]): # if its grid set
                    
                    return False # to false karo return
                    
                rows[r].add(board[r][c]) # other wise add to row set that row value same for others so that we remeber
                cols[c].add(board[r][c])
                squares[(r//3,c//3)].add(board[r][c])
                
        return True

        