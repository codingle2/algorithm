N, M = map(int, input().split())

visited = [False] * (N + 1)
result = []

def dfs():

    for i in range(1, N + 1):      
        if len(result) == M:
            print(*result)
            return

        visited[i] = True
        result.append(i)

        dfs()

        visited[i] = False
        result.pop()

dfs()
