from fastapi.routing import APIRouter
from fastapi import Request, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from utils.database import get_db
from sqlalchemy import select
from uuid import uuid4


from utils.schemas import NotificationSchema
from models.notification import Notification
from utils.constants import NotificationStates
from utils.rabbitmq import publish_message


notification_router = APIRouter(prefix="/notification")


@notification_router.post("/")
async def notify(request: Request, notification_data: NotificationSchema, db: AsyncSession = Depends(get_db)):
    
    """
    The flow will be - 
    1) create notification row
    # 2) Create attempt row
    3) push to rabbit mq
    """

    state_id_map = request.app.state.state_id_map

    pending_state = state_id_map[NotificationStates.PENDING]

    request_id = uuid4().hex
    new_notification = Notification(
        request_id = request_id,
        client_id = notification_data.client_id,
        type_id = notification_data.type_id,
        provider_id = notification_data.provider_id,
        scheduled_at = notification_data.scheduled_at,
        priority_id = notification_data.priority_id,
        destination = notification_data.destination,
        payload = notification_data.payload,
        state_id = pending_state
        )

    db.add(new_notification)
    
    try:
        await db.commit()
        await db.refresh(new_notification)

        published = await publish_message("", request_id)

        if published:
            published_state = state_id_map[NotificationStates.QUEUED]
            print("published=", published)
            new_notification.state_id = published_state

        await db.commit()
        await db.refresh(new_notification)

        return new_notification
    except Exception as e:
        await db.rollback()
        raise HTTPException(
            status_code=400, 
            detail=f"Database error: {str(e)}"
        )
    
    
    


