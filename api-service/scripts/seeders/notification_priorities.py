from sqlalchemy import select

from models.notification import NotificationPriority


PRIORITIES = [
    "HIGH",
    "MEDIUM",
    "LOW",
]


async def seed_notification_priorities(session):
    result = await session.execute(
        select(NotificationPriority.name)
    )

    existing = set(result.scalars().all())

    new_states = [
        NotificationPriority(name=name)
        for name in PRIORITIES
        if name not in existing
    ]

    if new_states:
        session.add_all(new_states)
        # await session.commit()
        print(f"Inserted {len(new_states)} notification priorities.")
    else:
        print("Notification priorities already seeded.")

