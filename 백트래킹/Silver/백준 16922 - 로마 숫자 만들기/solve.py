N = int(input())

arrayList = [1, 5, 10, 50]
setList = set()

def dfs(depth, start, current_sum):

    if depth == N:
        setList.add(current_sum)
        return 


    for i in range(start, len(arrayList)):
        dfs(depth + 1, i , current_sum + arrayList[i])

dfs(0, 0, 0)
print(len(setList))

