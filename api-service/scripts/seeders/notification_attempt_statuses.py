from sqlalchemy import select

from models.notification import NotificationAttemptStatus


STATUSES = [
    "ATTEMPTING",
    "SUCCESS",
    "FAILED"
]


async def seed_notification_attempt_statuses(session):
    result = await session.execute(
        select(NotificationAttemptStatus.name)
    )

    existing = set(result.scalars().all())

    new_states = [
        NotificationAttemptStatus(name=name)
        for name in STATUSES
        if name not in existing
    ]

    if new_states:
        session.add_all(new_states)
        # await session.commit()
        print(f"Inserted {len(new_states)} notification attempt statuses.")
    else:
        print("Notification attempt statuses already seeded.")


