from aiogram import Router
from .start import router as start_router
from .maker import router as maker_router
from .export import router as export_router
from .health import router as health_router

def setup_routers() -> Router:
    root_router = Router()
    root_router.include_router(start_router)
    root_router.include_router(maker_router)
    root_router.include_router(export_router)
    root_router.include_router(health_router)
    return root_router