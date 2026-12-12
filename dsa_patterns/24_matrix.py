"""
Matrix Manipulation

When to use (signals in the problem statement):
    - "Rotate the image 90 degrees in place", "transpose"
    - "Return elements in spiral order", "generate spiral matrix"
    - "Set matrix zeroes" / mark rows & columns with O(1) extra space
    - Grid neighbors: 4- or 8-directional moves, Game of Life
Core idea:
    - Rotate clockwise = transpose + reverse each row.
    - Spiral = shrink four boundaries (top, bottom, left, right) after each side.
    - In-place marking: reuse the first row/column (or encode two states in one
      value) to remember information without extra memory.
    - Keep a DIRECTIONS list and a bounds check helper for neighbor loops.
Complexity: O(R * C) time; O(1) extra space for the in-place versions
Common pitfalls:
    - Transposing a full square swaps every pair twice -> only loop j > i
    - Spiral on non-square matrices: re-check bounds before the bottom row / left column
    - Set zeroes: overwriting markers in row/col 0 before reading them
    - `[[0] * n] * m` creates m references to the SAME row; use a comprehension
Practice (NeetCode 150): Rotate Image, Spiral Matrix, Set Matrix Zeroes,
    Valid Sudoku (indexing boxes with (r // 3, c // 3)), Game of Life (related)
"""

DIRECTIONS_4 = [(0, 1), (1, 0), (0, -1), (-1, 0)]           # right, down, left, up
DIRECTIONS_8 = DIRECTIONS_4 + [(1, 1), (1, -1), (-1, 1), (-1, -1)]


# ---------------------------------------------------------------------------
# TEMPLATE: neighbor iteration with bounds checks
# ---------------------------------------------------------------------------
def neighbors(grid: list[list[int]], r: int, c: int, dirs=DIRECTIONS_4):
    rows, cols = len(grid), len(grid[0])
    for dr, dc in dirs:                       # 1. try every direction
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols: # 2. keep only in-bounds cells
            yield nr, nc


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def transpose(m: list[list[int]]) -> list[list[int]]:
    """Any shape (new matrix). Square in place: swap m[i][j], m[j][i] for j > i."""
    return [list(row) for row in zip(*m)]


def rotate_in_place(m: list[list[int]]) -> None:
    """Rotate square matrix 90 degrees clockwise = transpose + reverse rows."""
    n = len(m)
    for i in range(n):
        for j in range(i + 1, n):             # upper triangle only
            m[i][j], m[j][i] = m[j][i], m[i][j]
    for row in m:
        row.reverse()                         # counter-clockwise: reverse columns instead


def spiral_order(m: list[list[int]]) -> list[int]:
    out: list[int] = []
    top, bottom, left, right = 0, len(m) - 1, 0, len(m[0]) - 1
    while top <= bottom and left <= right:
        out.extend(m[top][c] for c in range(left, right + 1))          # top row ->
        top += 1
        out.extend(m[r][right] for r in range(top, bottom + 1))        # right col v
        right -= 1
        if top <= bottom:                                               # row left?
            out.extend(m[bottom][c] for c in range(right, left - 1, -1))   # bottom <-
            bottom -= 1
        if left <= right:                                               # col left?
            out.extend(m[r][left] for r in range(bottom, top - 1, -1))     # left col ^
            left += 1
    return out


def set_zeroes(m: list[list[int]]) -> None:
    """O(1) space: use row 0 / col 0 as markers; remember row 0's own state."""
    rows, cols = len(m), len(m[0])
    first_row_zero = any(m[0][c] == 0 for c in range(cols))
    for r in range(1, rows):
        for c in range(cols):
            if m[r][c] == 0:
                m[0][c] = 0                   # mark column c
                m[r][0] = 0                   # mark row r
    for r in range(1, rows):                  # apply markers (skip row 0 for now)
        for c in range(cols - 1, -1, -1):     # right-to-left so col 0 marker is read last
            if m[r][0] == 0 or m[0][c] == 0:
                m[r][c] = 0
    if first_row_zero:
        for c in range(cols):
            m[0][c] = 0


def game_of_life(board: list[list[int]]) -> None:
    """In-place two-state encoding: bit 0 = current, bit 1 = next."""
    for r in range(len(board)):
        for c in range(len(board[0])):
            live = sum(board[nr][nc] & 1 for nr, nc in neighbors(board, r, c, DIRECTIONS_8))
            if live == 3 or (board[r][c] & 1 and live == 2):
                board[r][c] |= 2              # alive in the next generation
    for row in board:
        for c in range(len(row)):
            row[c] >>= 1                      # shift next state into place


if __name__ == "__main__":
    g = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert sorted(neighbors(g, 0, 0)) == [(0, 1), (1, 0)]
    assert len(list(neighbors(g, 1, 1, DIRECTIONS_8))) == 8
    assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    rotate_in_place(g)
    assert g == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    assert spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
    assert spiral_order([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]) == \
        [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
    assert spiral_order([[1], [2], [3]]) == [1, 2, 3]
    z = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
    set_zeroes(z)
    assert z == [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]
    z = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    set_zeroes(z)
    assert z == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]
    life = [[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]
    game_of_life(life)
    assert life == [[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]]
    print("24_matrix.py: all examples passed")
