import os

from dotenv import load_dotenv
from supabase import create_client
from datetime import datetime, timedelta, timezone

# 상위 과정 폴더에 있는 .env를 읽습니다.
load_dotenv()


class DBError(Exception):
    pass


def get_client():
    url = os.getenv("SUPABASE_URL", "").strip()
    key = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "").strip()
    if not url or not key:
        raise DBError("04의 .env에 Supabase URL과 서버용 키를 입력하세요.")
    try:
        return create_client(url, key)
    except Exception:
        raise DBError("Supabase 연결 설정을 확인하세요.") from None
    
def get_ko_time(str_date):
    kst = timezone(timedelta(hours=9))
    iso_date = datetime.fromisoformat(str_date)
    return iso_date.astimezone(kst).strftime("%Y년%m월%d일 %H:%M:%S")

def get_date_key():
    ""
    kst = timezone(timedelta(hours=9))
    now = datetime.now(kst)
    return now.strftime("%Y%m%d%H%M%S%f")


def get_item(item_id):
    """  """
    try:
        item = get_client().table("item").select("*").eq("id", item_id).execute().data[0]
    except:
        raise Exception("ID 조회 문제 발생")
    return item

def create_item(name, price, rate):
    """ Name, Price, Rate를 입력 하면 DB에 저장 됩니다. """
    record = {
        "id": get_date_key(),
        "name": name,
        "price": price,
        "rate": rate
    }
    # [{}]
    try:
        result = get_client().table("item").insert(record).execute().data[0]
    except:
        raise Exception("입력시 문제 발생")
    return result


def list_items():
    ""
    # [{}]
    try:
        rows = get_client().table("item").select("*").execute().data
    except:
        raise Exception("조회시 오류")
    return rows

def update_item(item_id, name, price, rate):
    ""
    # updated_at은 수정할 때 지금 시간으로 넣습니다.
    record = {
        "name": name,
        "price": price,
        "rate": rate,
        "updated_at": datetime.now(timezone(timedelta(hours=9))).isoformat()
    }
    try:
        item = get_client().table("item").update(record).eq("id", item_id).execute().data[0]
    except:
        raise Exception("수정시 오류")
    return item


def delete_item(item_id):
    ""
    try:
        item = get_client().table("item").delete().eq("id", item_id).execute().data
    except:
        raise Exception("삭제시 오류")
    return item[0]
