
N = int(input())

arrayList = list(map(int, input().split()))
operators = list(map(int, input().split()))


max_result = -float('inf')
min_result = float('inf')

def dfs(depth, total):

    global max_result, min_result

    if depth == N:
        max_result = max(max_result, total)
        min_result = min(min_result, total)
        return

    # 덧셈
    if operators[0] > 0:
        operators[0] -= 1
        dfs(depth + 1, total + arrayList[depth])
        operators[0] += 1

    # 뺄셈
    if operators[1] > 0:
        operators[1] -= 1
        dfs(depth + 1, total - arrayList[depth])
        operators[1] += 1

    # 곱셈
    if operators[2] > 0:
        operators[2] -= 1
        dfs(depth + 1, total * arrayList[depth])
        operators[2] += 1

    # 나눗셈
    if operators[3] > 0:
        operators[3] -= 1

        if total > 0:
            next_total = total // arrayList[depth]
        else:
            next_total = -(abs(total) // arrayList[depth])

        dfs(depth + 1, next_total)
        operators[3] += 1

dfs(1, arrayList[0])

print(max_result)
print(min_result)