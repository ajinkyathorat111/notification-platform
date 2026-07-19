from contextlib import asynccontextmanager
from fastapi import FastAPI
import uvicorn
from api.router import router
from sqlalchemy import select

from utils.database import get_db
from models.notification import NotificationState


@asynccontextmanager
async def lifespan(app: FastAPI):

    db_gen = get_db()
    session = await anext(db_gen)
    
    try:
        result = await session.execute(select(NotificationState))
        constants_list = result.scalars().all()
        
        state_id_map = {}
        for item in constants_list:
            state_id_map[item.name] = item.id
            
        app.state.state_id_map = state_id_map
        
    finally:
        try:
            await anext(db_gen)
        except StopAsyncIteration:
            pass

    yield 


app = FastAPI(lifespan=lifespan)

app.include_router(router)


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

