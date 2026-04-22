const fs = require('fs');
const [N, M] = fs.readFileSync(0, 'utf-8').trim().split(' ').map(Number);

const visited = Array(N + 1).fill(false);
const arrayList = [];
let result = "";

function dfs(depth) {    
    if(depth === M) {
        result += arrayList.join(" ") + "\n";
        return;
    }

    for(let i = 1; i <= N; i++) {
        if(!visited[i]) {
            visited[i] = true;
            arrayList.push(i);

            dfs(depth + 1);

            arrayList.pop();
            visited[i] = false;
        }
    }
}

dfs(0);
console.log(result);