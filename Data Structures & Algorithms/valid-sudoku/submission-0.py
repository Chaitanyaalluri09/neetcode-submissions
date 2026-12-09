class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        subboxes=defaultdict(set)
        for i in range(len(board)):
            rowsset=set()
            columnsset=set()
            for j in range(len(board[i])):
                if board[i][j] in rowsset:
                    return False
                if board[j][i] in columnsset:
                    return False
                if board[i][j]!=".":
                    rowsset.add(board[i][j])
                if board[j][i]!=".":
                    columnsset.add(board[j][i])
                if board[i][j] in subboxes[(i//3,j//3)]:
                    return False
                if board[i][j]!=".":
                    subboxes[(i//3,j//3)].add(board[i][j])
        return True
