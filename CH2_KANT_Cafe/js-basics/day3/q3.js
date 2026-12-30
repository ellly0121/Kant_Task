// 문제 3. 주문 폼 제출하기

// 1. 주문 목록 orders (빈 배열)
let orders = [];

// 2. 폼 선택 + submit 이벤트 등록 + 새로고침 막기
const form = document.querySelector("#order-form");

form.addEventListener("submit", (event) => {
  event.preventDefault();

  // 3. FormData → 객체 data
  const data = Object.fromEntries(new FormData(form));
  // console.log(data);

  // 4. 객체 스프레드로 no 추가 → order
  const order = { ...data, no: orders.length + 1 };
  // 5. 배열 스프레드로 orders 갱신 (push 금지)
  orders = [...orders, order];
  // console.log(orders);
  // 6. #order-msg 메시지 표시
  const msgE1 = document.querySelector("#order-msg");
  msgE1.textContent = `${order.customer}님, ${order.menu} ${order.qty}잔 주문 완료! (주문번호 ${order.no})`;
  // 7. <li> 만들어 #order-list에 추가
  const listE1 = document.querySelector("#order-list");
  const li = document.createElement("li");

  li.textContent = `#${order.no} ${order.customer} - ${order.menu} x ${order.qty}`;
  listE1.append(li);

  // 8. 콘솔: orders.length, typeof order.qty
  console.log(orders.length, typeof order.qty);
  // 9. 폼 비우기
  form.reset();
});
