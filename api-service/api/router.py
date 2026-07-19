from fastapi.routing import APIRouter
from api.health import health_router
from api.notification import notification_router


router = APIRouter()

router.include_router(health_router)
router.include_router(notification_router)

