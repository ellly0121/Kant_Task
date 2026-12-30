from enum import Enum
from pydantic import BaseModel 

# Enum = 정해진 값만 고를 수 있는 객관식 보기
# 4. 맡길 수 있는 기기 종류
class Device (str, Enum):
    phone = "phone"
    laptop = "laptop"
    tablet = "tablet"

# 5. 수리가 어디까지 됐는지
class RepairStatus(str, Enum):
    received = "received"       # 접수됨
    repairing = "repairing"     # 수리 중
    done = "done"               # 끝남

# BaseModel = 어떤 칸에 어떤 타입이 들어가는지 정하는 양식
# 6-1. 기계가 보관하는 접수 (7칸)
class Repair(BaseModel):
    id : int
    customer : str
    contact : str           # 연락처, 가게만 봐요
    device : Device
    symptom : str
    status : RepairStatus
    part_price : int        # 부품값, 기계만 봄

# 6-2. 손님에게 보여주는 접수(5칸)
class RepairOut(BaseModel):
    id : int
    customer : str
    device : Device
    symptom : str
    status : RepairStatus

# 6-3. 손님이 낼 수리비 (3칸)
class Bill(BaseModel):
    id : int
    device : Device
    total : int             # 부품값 + 작업비

