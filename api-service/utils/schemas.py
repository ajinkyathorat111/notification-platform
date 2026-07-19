from pydantic import BaseModel, field_validator, Field, ValidationError
from typing import Optional
from datetime import datetime



class NotificationSchema(BaseModel):

    # request_id: str
    client_id: int
    type_id: int
    provider_id: int
    scheduled_at: Optional[datetime]
    priority_id: int
    destination: str
    payload: dict

    @field_validator('scheduled_at', mode='before')
    @classmethod
    def parse_custom_datetime(cls, value: str) -> datetime:
        # if not value:
        #     return None
        if isinstance(value, str):
            return datetime.strptime(value, '%d-%m-%Y %H:%M')
        return value

