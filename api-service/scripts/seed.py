import asyncio
from utils.database import AsyncSessionLocal


from scripts.seeders.notification_types import (
    seed_notification_types,
)

from scripts.seeders.notification_providers import (
    seed_notification_providers,
)

from scripts.seeders.notification_states import (
    seed_notification_states,
)

from scripts.seeders.notification_priorities import (
    seed_notification_priorities,
)

from scripts.seeders.notification_attempt_statuses import (
    seed_notification_attempt_statuses
)

async def main():
    async with AsyncSessionLocal() as session:
        async with session.begin():
            await seed_notification_types(session)
            await seed_notification_providers(session)
            await seed_notification_states(session)
            await seed_notification_priorities(session)
            await seed_notification_attempt_statuses(session)


if __name__ == "__main__":
    asyncio.run(main())

