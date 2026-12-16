N = int(input())

arrayList = []
visited = [False] * (N + 1)

def dfs(depth):
    if len(arrayList) == N:
        print(*arrayList)

    
    for i in range(1, N + 1):
        if visited[i] == False:
            visited[i] = True
            arrayList.append(i)

            dfs(depth + 1)

            visited[i] = False
            arrayList.pop()

dfs(1)