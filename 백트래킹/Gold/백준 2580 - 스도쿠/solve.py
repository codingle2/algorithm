import sys

board = [list(map(int, input().split())) for _ in range(9)]
empty = []

# 이미 사용 중인 숫자를 기록할 배열 (행, 열, 3x3 박스)
row_used = [[False] * 10 for _ in range(9)]
col_used = [[False] * 10 for _ in range(9)]
box_used = [[False] * 10 for _ in range(9)]

# 0인 것 넣기 + 사용된 숫자 true 표시
for i in range(9):
    for j in range(9):
        
        val = board[i][j]

        if val == 0:
            empty.append((i, j))
        else:
            row_used[i][val] = True
            col_used[j][val] = True
            box_used[(i // 3) * 3 + (j // 3)][val] = True


def dfs(depth):
    if depth == len(empty):
        for row in board:
            print(*row)

        sys.exit(0)

    r, c = empty[depth]
    b = (r // 3) * 3 + (c // 3)

    for num in range(1, 10):
        if not row_used[r][num] and not col_used[c][num] and not box_used[b][num]:
            board[r][c] = num
            row_used[r][num] = col_used[c][num] = box_used[b][num] = True

            dfs(depth + 1)

            board[r][c] = 0
            row_used[r][num] = col_used[c][num] = box_used[b][num] = False

dfs(0)