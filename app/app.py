from app.model.item import Item
# from app.api.db import *
import app.api.db as db

from fastapi import FastAPI

app = FastAPI(title="Item API")

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/item/get/{id}")
def item_get(id: str):
    """ 특정 ID로 Item 한건 조회 """
    try:
        result = db.get_item(id)
    except:
        return {"status_code": 405, "msg":"조회 시 오류 발생"}
    return result

@app.get("/item/getall")
def item_getall():
    """ Item 전체 조회 """
    # [{},{}]
    result = db.list_items()
    return result

@app.post("/item/create")
def item_create(item: Item):
    """ Item 신규 등록  """
    result = db.create_item(item.name, item.price, item.rate)
    return result

@app.delete("/item/delete/{id}")
def item_delete(id: str):
    """ Item 삭제  """
    try:
        result = db.delete_item(id)
    except:
        return {"status_code": 406, "msg": "삭제 시 오류"}
    return result

@app.put("/item/update/{id}")
def item_update(id: str, item: Item):
    """ Item 수정  """
    try:
        result = db.update_item(id, item.name, item.price, item.rate)
    except: 
        return {"status_code": 406, "msg": "수정 시 오류"}
    return result
