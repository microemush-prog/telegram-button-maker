from aiogram import Router, F
from aiogram.types import CallbackQuery, BufferedInputFile
from ..storage import get_storage
from ..utils.json_helper import export_to_json

router = Router()

@router.callback_query(F.data == "finish")
async def finish_keyboard(callback: CallbackQuery):
    storage = get_storage()
    buttons = await storage.get_buttons(callback.from_user.id)
    if not buttons:
        await callback.answer("No buttons!", show_alert=True)
        return
    json_str = export_to_json(buttons)
    await callback.message.answer_document(
        BufferedInputFile(json_str.encode(), filename="keyboard.json"),
        caption="✅ Your inline keyboard JSON!"
    )
    await callback.message.answer(
        "What next?",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🆕 New Keyboard", callback_data="new_keyboard")]
        ])
    )
    await storage.clear_buttons(callback.from_user.id)
    await callback.answer()

@router.callback_query(F.data == "noop")
async def noop(callback: CallbackQuery):
    await callback.answer()