class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = {}

        for row in range(9):
            for col in range(9):
                digit = board[row][col]

                if digit == ".":
                    continue

                box = (row // 3, col // 3)
                if box not in boxes:
                    boxes[box] = set()

                if digit in rows[row] or digit in cols[col] or digit in boxes[box]:
                    return False

                rows[row].add(digit)
                cols[col].add(digit)
                boxes[box].add(digit)

        return True