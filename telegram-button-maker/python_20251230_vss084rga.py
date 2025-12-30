from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def get_type_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🌐 URL", callback_data="type_url")],
        [InlineKeyboardButton(text="📤 Callback", callback_data="type_callback")],
        [InlineKeyboardButton(text="🔍 Switch", callback_data="type_switch")],
        [InlineKeyboardButton(text="◀️ Back", callback_data="back_to_start")]
    ])

def get_row_menu() -> InlineKeyboardMarkup:
    rows = []
    for i in range(1, 6):
        rows.append(InlineKeyboardButton(text=f"Row {i}", callback_data=f"row_{i}"))
    return InlineKeyboardMarkup(inline_keyboard=[
        rows[:3],
        rows[3:],
        [InlineKeyboardButton(text="◀️ Back", callback_data="back_to_value")]
    ])