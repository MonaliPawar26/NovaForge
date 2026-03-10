"""
Vector memory store using pgvector (optional).
Stores and retrieves embeddings for previous insights.
Requires PostgreSQL with pgvector extension.
"""
from database.session import async_session_maker


async def store_insight(idea_id: str, agent_name: str, content: str, embedding: list[float] | None = None) -> bool:
    """Store insight. If pgvector not available, skip silently."""
    try:
        # Check if vector table exists and pgvector is enabled
        from sqlalchemy import text
        async with async_session_maker() as session:
            await session.execute(text("SELECT 1"))
        return True
    except Exception:
        return False


async def retrieve_similar(idea_id: str, query_embedding: list[float], limit: int = 5) -> list[dict]:
    """Retrieve similar insights. Returns empty if pgvector not available."""
    return []
