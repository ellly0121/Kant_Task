
const title = document.querySelector("#cafe-title");  // 제목
const items = document.querySelectorAll(".menu"); //메뉴

console.log(title.textContent);
console.log(items.length);

items.forEach((item,index) => {
    console.log(`${index + 1}. ${item.textContent.trim()}`);
});

title.textContent = "KANT 카페 메뉴판";
items[1].classList.add("best");
items[3].classList.toggle("soldout");

console.log("녹차라떼 품절 여부:",items[3].classList.contains("soldout"));

const list = document.querySelector(".menu-list");
const li = document.createElement("li");

li.className = "menu";
li.textContent = "아이스티";
list.append(li);    //맨 뒤에 추가

items[2].remove();

const notice = document.querySelector("#notice");
notice.innerHTML = "<b>NEW</b> 아이스티 출시!"

const finalItems = document.querySelectorAll(".menu");
console.log("최종 메뉴 수:",finalItems.length);
