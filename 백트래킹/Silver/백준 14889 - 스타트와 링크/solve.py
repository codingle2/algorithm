N = int(input())

arrayList = [list(map(int, input().split())) for _ in range(N)]

start = [0]

def calculate(team):
    total = 0

    for i in range(len(team)):
        for j in range(i + 1, len(team)):
            a = team[i]
            b = team[j]

            total += arrayList[a][b] + arrayList[b][a]

    return total



def dfs(depth):

    if len(start) == N // 2:

        link = [i for i in range(N) if i not in start]

        startScore = calculate(start)
        linkScore = calculate(link)

        return abs(startScore - linkScore)

    min_diff = float('inf')

    for i in range(depth, N):
        start.append(i)

        min_diff = min(min_diff, dfs(i + 1))

        start.pop()

    return min_diff

