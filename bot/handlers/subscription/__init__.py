from aiogram import Router



from .add import router as add_router


router = Router()

router.include_router(add_router)
