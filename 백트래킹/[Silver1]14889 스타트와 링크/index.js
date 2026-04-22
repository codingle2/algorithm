const fs = require("fs");
const input = fs.readFileSync(0, "utf-8").trim().split("\n");

const N = Number(input[0]);
const arrayList = [];

for(let i = 1; i <= N; i++) {
    arrayList.push(input[i].trim());
}

const visited = Array(N).fill(false);

let min = Infinity;
function dfs(start, depth) {
  // N/2명 선택 완료
  if (depth === N / 2) {
    let teamA = 0;
    let teamB = 0;

    for (let i = 0; i < N; i++) {
      for (let j = i + 1; j < N; j++) {
        if (visited[i] && visited[j]) {
          teamA += S[i][j] + S[j][i];
        } else if (!visited[i] && !visited[j]) {
          teamB += S[i][j] + S[j][i];
        }
      }
    }

    min = Math.min(min, Math.abs(teamA - teamB));
    return;
  }

  for (let i = start; i < N; i++) {
    visited[i] = true;
    dfs(i + 1, depth + 1);
    visited[i] = false;
  }
}

dfs(0, 0);