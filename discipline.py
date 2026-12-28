from fastapi import APIRouter
from databases import get_db

router = APIRouter()

@router.get("/disciplines")
def get_disciplines():
    with get_db() as conn:
        with conn.cursor() as cur:
           cur.execute("SELECT id, name FROM disciplines ORDER BY id")
           rows = cur.fetchall()
        return [{"id": r[0], "name": r[1]} for r in rows]