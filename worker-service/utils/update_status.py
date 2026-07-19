from utils.database import get_db
from sqlalchemy import select
from models.notification import NotificationState, Notification
from utils.constants import NotificationStates




async def get_state_id_map():
    db_gen = get_db()
    session = await anext(db_gen)
    
    state_id_map = {}
    try:
        result = await session.execute(select(NotificationState))
        constants_list = result.scalars().all()
        
        
        for item in constants_list:
            state_id_map[item.name] = item.id

        return state_id_map

    except Exception as e:
        print(e)
        return state_id_map 
           
    finally:
        try:
            await anext(db_gen)
        except StopAsyncIteration:
            pass



async def update_sent(request_id, state_id_map):
    db_gen = get_db()
    session = await anext(db_gen)
    
    try:
        stmt = select(Notification).where(Notification.request_id == request_id)
        result = await session.execute(stmt)
        result_li = result.scalars().all()
        
        print("result_li", result_li)
        result_li[0].state_id = state_id_map[NotificationStates.SENT]

        await session.commit()
        return True

    except Exception as e:
        print(e)
        return False 
           
    finally:
        try:
            await anext(db_gen)
        except StopAsyncIteration:
            pass

