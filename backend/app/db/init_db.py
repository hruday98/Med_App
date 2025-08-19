import logging
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.db.session import engine, Base
from app.crud.crud_user import crud_user
from app.schemas.user import UserCreate

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def create_first_superuser() -> None:
    async with AsyncSession(engine) as db:
        try:
            user = await crud_user.get_by_email(db, email=settings.FIRST_SUPERUSER)
            if not user:
                user_in = UserCreate(
                    email=settings.FIRST_SUPERUSER,
                    password=settings.FIRST_SUPERUSER_PASSWORD,
                    is_superuser=True,
                )
                await crud_user.create(db, obj_in=user_in)
                logger.info("Superuser created")
            else:
                logger.info("Superuser already exists")
        except Exception as e:
            logger.error(f"Error creating superuser: {e}")