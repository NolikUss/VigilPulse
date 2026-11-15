from aiogram import Router


from .alive import router as alive_router
from .error_command import router as error_router
from .testdb import router as testdb_router


router = Router()

router.include_router(alive_router)
router.include_router(testdb_router)
router.include_router(error_router)