import asyncio
import logging
import os
import sentry_sdk
from sentry_sdk.integrations.logging import LoggingIntegration
from aiogram import Bot, Dispatcher
from .config import settings
from .handlers import setup_routers

# Initialize Sentry
if os.getenv("SENTRY_DSN"):
    sentry_sdk.init(
        dsn=os.getenv("SENTRY_DSN"),
        integrations=[LoggingIntegration(
            level=logging.INFO,
            event_level=logging.ERROR
        )],
        traces_sample_rate=0.1,
        environment=os.getenv("ENVIRONMENT", "production"),
        release=os.getenv("GIT_SHA", "local")
    )
    logging.info("✅ Sentry initialized")

logger = logging.getLogger(__name__)

async def main():
    logging.basicConfig(level=logging.INFO)
    bot = Bot(token=settings.BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(setup_routers())
    
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())