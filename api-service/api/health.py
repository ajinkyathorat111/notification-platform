from fastapi.routing import APIRouter


health_router = APIRouter()

@health_router.get("/health")
def health_check():
    return {"status": "ok"}

