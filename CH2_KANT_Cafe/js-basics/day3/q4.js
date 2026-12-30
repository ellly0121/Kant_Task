// 문제 4. 주문 데이터 안전하게 다루기  (node q4.js)

// ① parseOrder(text) — try / catch / finally
function parseOrder(text) {
  try {
    return JSON.parse(text);
  } catch (error) {
    console.log("주문 읽기 실패:", error.name);
    return null;
  } finally {
    console.log("주문 데이터 확인 끝");
  }
}
const text1 = '{"menu":"카페라떼","qty":2,"customer":{"name":"김칸트"}}';
const text2 = "{menu: 카페라떼}";

// order1, order2 만들기

const order1 = parseOrder(text1);
const order2 = parseOrder(text2);

// ② ?. 와 ?? 로 3줄 출력
order1?.customer?.name ?? "비회원";

console.log(order1?.customer?.name ?? "비회원");
console.log(order1?.customer?.phone ?? "연락처 없음");
console.log(order2?.menu ?? "주문 없음");

// ③ usePoint(point, price) — throw new Error

// try / catch 로 두 번 호출
