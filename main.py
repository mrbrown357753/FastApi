from fastapi import FastAPI
from app.routes.issues import router as issues_router
from app.middleware.timer import timing_middleware
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.middleware("http")(timing_middleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    )

app.include_router(issues_router)











# items = [
#     {"id" : 1, "name": "sarim"},
#     {"id" : 2, "name" : "khan"}
# ]

# @app.get("/health")
# def health_check():
#     return {"status": "success"}

# @app.get("/items/{item_id}")
# def get_item(item_id: int):
#     for item in items:
#         if(item['id'] == item_id):
#             return item
#     return {"error": "item not found"}

# @app.get("/items")
# def get_items():
#     return items

# @app.post("/addItem")
# def add_item(item: dict):
#     items.append(item)
#     return items