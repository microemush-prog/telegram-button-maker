from abc import ABC, abstractmethod
from typing import List, Dict

class StorageBase(ABC):
    @abstractmethod
    async def get_buttons(self, user_id: int) -> List[Dict]: ...
    @abstractmethod
    async def save_buttons(self, user_id: int, buttons: List[Dict]) -> None: ...
    @abstractmethod
    async def clear_buttons(self, user_id: int) -> None: ...