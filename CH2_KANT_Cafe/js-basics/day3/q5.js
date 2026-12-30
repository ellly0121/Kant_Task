// 문제 5. 커피 만들기 비동기 처리  (node q5.js)

// ① 실행 순서 확인 (확인 후 주석 처리)



// ② 제공 코드
function makeCoffee(menu, ms) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (menu === "") {
        reject(new Error("메뉴를 선택해 주세요"));
      } else {
        resolve(`${menu} 완성`);
      }
    }, ms);
  });
}

// async function main() 작성 + 호출



// ⭐ 도전 과제 (선택) — fetch

