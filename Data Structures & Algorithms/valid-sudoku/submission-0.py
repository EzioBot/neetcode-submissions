class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
                
        #for row 
        for i in range(9): 
            row = set() 
            for j in range(9): 
                value = board[i][j]
                if value in row: 
                    return False 
                elif value != ".":
                    row.add(value) 
        # print(row)
        #for colomn 
        for i in range(9): 
            colomn = set() 
            for j in range(9): 
                value = board[j][i]
                if value in colomn: 
                    return False 
                elif value != ".":
                    colomn.add(value)
        # print(colomn)
        #for 3x3 boxes 
        boxes = [(0,0),(0,3),(0,6),
            (3,0),(3,3),(3,6),
            (6,0),(6,3),(6,6)]
        # print(box)
        for r, c in boxes:
            box = set()

            for i in range(r, r + 3):
                for j in range(c, c + 3):
                    value = board[i][j]

                    if value in box:
                        return False
                    elif value != ".":
                        box.add(value)

        return True
                    




