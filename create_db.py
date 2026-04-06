import asyncio
from app.db.session import engine
from app.db.base import Base

# Import all models here to register them with Base
from app.models.user import User
# from app.models.product import Product
# from app.models.order import Order

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("Database initialized")

if __name__ == "__main__":
    asyncio.run(init_db())
