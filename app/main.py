from fastapi import FastAPI, BackgroundTasks, Depends
from app.auth import router as auth_router
from app.deps import get_current_user
from app.background_tasks import load_students_from_csv, delete_students_by_ids
from app.cache import get_cache, set_cache

app = FastAPI(title="Students API")

app.include_router(auth_router)


# 🔹 Шаг 1 — загрузка CSV
@app.post("/load-csv")
def load_csv(file_path: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(load_students_from_csv, file_path)
    return {"message": "CSV loading started"}


# 🔹 Шаг 2 — удаление
@app.delete("/students")
def delete_students(ids: list[int], background_tasks: BackgroundTasks):
    background_tasks.add_task(delete_students_by_ids, ids)
    return {"message": "Deletion started"}


# 🔹 Шаг 3 — кэшированный GET
@app.get("/students")
def get_students(user=Depends(get_current_user)):
    cache_key = "students"

    cached = get_cache(cache_key)
    if cached:
        return {"source": "cache", "data": cached}

    # тут должен быть реальный запрос в БД
    data = [{"example": "student"}]

    set_cache(cache_key, data)

    return {"source": "db", "data": data}