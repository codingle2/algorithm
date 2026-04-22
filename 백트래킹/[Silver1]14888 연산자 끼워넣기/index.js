const fs = require('fs');
const input = fs.readFileSync(0, 'utf-8').trim().split('\n');

const N = Number(input[0]);
const numbers = input[1].split(' ').map(Number);
let [plus, minus, multiply, divide] = input[2].split(' ').map(Number);

let max = -Infinity;
let min = Infinity;

function dfs(index, current) {
  // 모든 숫자 사용 완료
  if (index === N) {
    max = Math.max(max, current);
    min = Math.min(min, current);
    return;
  }

  // + 
  if (plus > 0) {
    plus--;
    dfs(index + 1, current + numbers[index]);
    plus++;
  }

  // -
  if (minus > 0) {
    minus--;
    dfs(index + 1, current - numbers[index]);
    minus++;
  }

  // *
  if (multiply > 0) {
    multiply--;
    dfs(index + 1, current * numbers[index]);
    multiply++;
  }

  // /
  if (divide > 0) {
    divide--;
    dfs(index + 1, Math.trunc(current / numbers[index]));
    divide++;
  }
}

// 시작은 첫 번째 숫자부터
dfs(1, numbers[0]);

console.log(max);
console.log(min);