import asyncio

from sqlalchemy import text

from app.db.session import engine


async def test_connection():
    try:
        async with engine.connect() as conn:
            result = await conn.execute(text("SELECT version()"))

            print("✅ Database Connected Successfully")
            print(result.scalar())

    except Exception as e:
        print("❌ Database Connection Failed")
        print(e)

    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(test_connection())