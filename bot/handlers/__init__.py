from aiogram import Router


from .alive import router as alive_router
from .error_command import router as error_router
from .menu import router as menu_router



router = Router()

router.include_router(alive_router)
router.include_router(menu_router)



# Всегда оставлять последним, чтобы роутер не перехватывал все команды как неизвестные
router.include_router(error_router)