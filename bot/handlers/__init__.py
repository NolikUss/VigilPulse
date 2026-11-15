from aiogram import Router


from .alive import router as alive_router
from .error_command import router as error_router
from .menu import router as menu_router
from .subscription import router as subscription_router


router = Router()

router.include_router(alive_router) # Команда для проверки жизнеспособности бота
router.include_router(menu_router) # Вызов менюшки
router.include_router(subscription_router) # Взаимодействия с подписками.


# Всегда оставлять последним, чтобы роутер не перехватывал все команды как неизвестные
router.include_router(error_router)