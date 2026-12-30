from fastapi import APIRouter, HTTPException

from models.repair import Bill, Device, Repair, RepairOut, RepairStatus

# 접수 주소를 모아 두는 곳, 아래 모든 주소 앞에 /repairs가 자동으로 붙음
router = APIRouter(prefix="/repairs")

# 수리 접수 5건 (가게가 보관하는 원본데이터)
repairs = [
    Repair(id=1, customer="김하늘", contact="010-0000-0001", device=Device.phone,
           symptom="화면이 깨졌어요", status=RepairStatus.done, part_price=80000),
    Repair(id=2, customer="이바다", contact="010-0000-0002", device=Device.laptop,
           symptom="전원이 안 켜져요", status=RepairStatus.repairing, part_price=120000),
    Repair(id=3, customer="박나무", contact="010-0000-0003", device=Device.tablet,
           symptom="충전이 안 돼요", status=RepairStatus.received, part_price=0),
    Repair(id=4, customer="최구름", contact="010-0000-0004", device=Device.laptop,
           symptom="키보드가 안 눌려요", status=RepairStatus.done, part_price=45000),
    Repair(id=5, customer="정별", contact="010-0000-0005", device=Device.phone,
           symptom="배터리가 빨리 닳아요", status=RepairStatus.received, part_price=0),
]


# GET /repairs : 접수 전체 목록
# -> list[RepairOut] 덕분에 contact와 part_price가 빠져서 나감
@router.get("")
def get_repairs() -> list[RepairOut]:
    return repairs


# GET /repairs/status/done : 상태가 같은 접수만 고름
# 없는 상태(broken)가 오면 FastAPI가 알아서 422로 답함
@router.get("/status/{status}")
def get_repairs_by_status(status: RepairStatus) -> list[RepairOut]:
    result = []  # 고른 접수를 담을 빈 목록
    for repair in repairs:
        if repair.status == status:
            result.append(repair)
    return result


# GET /repairs/2 : 번호로 한 건 찾기
@router.get("/{repair_id}")
def get_repair(repair_id: int) -> RepairOut:
    for repair in repairs:  # 접수를 하나씩 꺼내서
        if repair.id == repair_id:  # 번호가 같으면
            return repair  # 바로 돌려주고 끝냄
    # 끝까지 찾아도 없으면 404
    raise HTTPException(status_code=404, detail=f"{repair_id}번 접수가 없어요")


# GET /repairs/1/bill : 수리비 계산
@router.get("/{repair_id}/bill")
def get_bill(repair_id: int) -> Bill:
    for repair in repairs:
        if repair.id == repair_id:
            # 1. 아직 안 끝난 수리면 400
            if repair.status != RepairStatus.done:
                raise HTTPException(status_code=400, detail="아직 수리가 끝나지 않았어요")

            # 2. 기기에 맞는 작업비 정하기
            if repair.device == Device.phone:
                labor = 20000
            elif repair.device == Device.laptop:
                labor = 30000
            else:  # 남은 건 tablet뿐
                labor = 25000

            # 3. 부품값 + 작업비 = 손님이 낼 돈
            total = repair.part_price + labor
            return Bill(id=repair.id, device=repair.device, total=total)

    # 같은 번호가 없으면 404
    raise HTTPException(status_code=404, detail=f"{repair_id}번 접수가 없어요")

# GET / repairs : 접수 전체 목록
# -> list[RepairOut] 덕분에 FastAPI 가 contact 와 part_price 를 빼고 내보냄
@router.get("")
def get_repairs() -> list[RepairOut]:
    return repairs

# GET / repairs/2 : 번호로 한 건 찾기
@router.get("/{repair_id}")
def get_repair(repair_id: int) -> RepairOut:
    for repair in repairs:  # 접수를 하나씩 꺼내서
        if repair.id == repair_id:  # 번호가 같으면
            return repair  # 바로 돌려주고 함수를 끝낸다
    # 여기까지 왔다면 끝까지 찾아도 없었다
    raise HTTPException(status_code=404, detail=f"{repair_id}번 접수가 없어요")


# GET /repairs/1/bill : 수리비 계산
@router.get("/{repair_id}/bill")
def get_bill(repair_id: int) -> Bill:
    for repair in repairs:
        if repair.id == repair_id:
            # 1. 아직 안 끝난 수리면 400으로 답하고 멈춤
            if repair.status != RepairStatus.done:
                raise HTTPException(status_code=400, detail="아직 수리가 끝나지 않았어요")

            # 2. 기기에 맞는 작업비를 정함
            if repair.device == Device.phone:
                labor = 20000
            elif repair.device == Device.laptop:
                labor = 30000
            else:  # 남은 건 tablet뿐
                labor = 25000

            # 3. 부품값 + 작업비 = 손님이 낼 돈
            total = repair.part_price + labor
            return Bill(id=repair.id, device=repair.device, total=total)

    # 같은 번호가 없으면 404
    raise HTTPException(status_code=404, detail=f"{repair_id}번 접수가 없어요")