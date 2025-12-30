from aiogram import Router, types
from aiogram.filters import Command
from ..storage import get_storage

router = Router()

@router.message(Command("health"))
async def health_check(message: types.Message):
    try:
        storage = get_storage()
        if hasattr(storage, '_client'):
            await storage._client.ping()
        await message.answer("✅ Bot is healthy!")
    except Exception as e:
        await message.answer(f"❌ Error: {str(e)}")