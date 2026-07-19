from sqlalchemy import select

from models.notification import NotificationState


STATES = [
    "PENDING",
    "QUEUED",
    "PROCESSING",
    "RETRYING",
    "SENT",
    "FAILED",
    "DLQ",
]


async def seed_notification_states(session):
    result = await session.execute(
        select(NotificationState.name)
    )

    existing = set(result.scalars().all())

    new_states = [
        NotificationState(name=name)
        for name in STATES
        if name not in existing
    ]

    if new_states:
        session.add_all(new_states)
        # await session.commit()
        print(f"Inserted {len(new_states)} notification states.")
    else:
        print("Notification states already seeded.")


