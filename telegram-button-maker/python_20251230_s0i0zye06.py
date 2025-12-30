import pytest
from src.bot.utils.json_helper import build_telegram_keyboard

def test_build_keyboard_single_url_button():
    buttons = [{"text": "Visit", "type": "url", "value": "https://ex.com", "row": 1}]
    result = build_telegram_keyboard(buttons)
    assert result["inline_keyboard"][0][0]["url"] == "https://ex.com"