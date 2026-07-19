from sqlalchemy import select

from models.notification import NotificationType


TYPES = [
    "EMAIL",
    "SMS",
    "WHATSAPP",
]


async def seed_notification_types(session):
    result = await session.execute(
        select(NotificationType.name)
    )

    existing = set(result.scalars().all())

    new_states = [
        NotificationType(name=name)
        for name in TYPES
        if name not in existing
    ]

    if new_states:
        session.add_all(new_states)
        # await session.commit()
        print(f"Inserted {len(new_states)} notification types.")
    else:
        print("Notification types already seeded.")

