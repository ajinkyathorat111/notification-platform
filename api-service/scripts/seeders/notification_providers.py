from sqlalchemy import select

from models.notification import NotificationProvider


PROVIDERS = [
    "SMTP",
    "AWS SES"
]



async def seed_notification_providers(session):
    result = await session.execute(
        select(NotificationProvider.name)
    )

    existing = set(result.scalars().all())

    new_states = [
        NotificationProvider(name=name)
        for name in PROVIDERS
        if name not in existing
    ]

    if new_states:
        session.add_all(new_states)
        # await session.commit()
        print(f"Inserted {len(new_states)} notification providers.")
    else:
        print("Notification providers already seeded.")

