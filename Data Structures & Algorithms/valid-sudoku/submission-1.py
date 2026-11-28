class Solution:

    def are_rows_unique(self,board: List[List[str]]) -> bool:
        for row in board:
            row_set=set()
            for ele in row:
                if ele==".":
                    continue # skip the . 
                if ele in row_set:
                    return False
                row_set.add(ele)
        return True
    
    def are_cols_unique(self,board: List[List[str]]) -> bool:
        cols_len= len(board[0])
        rows_len =len(board)
        for j in range(cols_len):
            col_set=set()
            for i in range(rows_len):
                ele=board[i][j]
                if ele=='.':
                    continue
                if ele in col_set:
                    return False
                col_set.add(ele)
        return True

    def are_squares_unique(self,board:List[List[str]])-> bool:
        for k_row in range(0,3):
            for k_col in range(0,3):
                sq_set=set()
                for i in range(k_row*3,(k_row+1)*3):
                    for j in range(k_col*3,(k_col+1)*3):
                        ele=board[i][j]
                        if ele=='.':
                            continue
                        if ele in sq_set:
                            return False
                        sq_set.add(ele)
        return True


    def isValidSudoku(self, board: List[List[str]]) -> bool:
        if not self.are_rows_unique(board) or not self.are_cols_unique(board) or not self.are_squares_unique(board):
            return False
        else:
            return True
        
        
        