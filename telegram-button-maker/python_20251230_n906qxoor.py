from .base import StorageBase

class MemoryStorage(StorageBase):
    def __init__(self):
        self._data = {}

    async def get_buttons(self, user_id: int) -> list:
        return self._data.get(user_id, [])

    async def save_buttons(self, user_id: int, buttons: list) -> None:
        self._data[user_id] = buttons

    async def clear_buttons(self, user_id: int) -> None:
        self._data.pop(user_id, None)