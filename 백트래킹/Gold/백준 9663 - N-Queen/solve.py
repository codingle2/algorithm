
N = int(input())

board = [0] * N
answer = 0

def check(row):
    for i in range(row):
        # 같은 열에 있는지 검사
        if board[row] == board[i]:
            return False

        # 대각선에 있는지 검사
        if abs(board[row] - board[i]) == abs(row - i):
            return False

    return True


def dfs(row):
    global answer

    # 모든 행에 퀸을 배치한 경우
    if row == N:
        answer += 1
        return

    # 현재 행의 모든 열 탐색
    for col in range(N):
        board[row] = col

        if check(row):
            dfs(row + 1)


dfs(0)

print(answer)
