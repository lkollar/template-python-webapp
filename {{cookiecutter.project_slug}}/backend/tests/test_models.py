"""Database model tests."""

import pytest
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User


@pytest.mark.asyncio
async def test_create_user(db_session: AsyncSession):
    """Test creating a user model."""
    user = User(name="John Doe", email="john@example.com")
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)

    assert user.id is not None
    assert user.name == "John Doe"
    assert user.email == "john@example.com"
    assert user.created_at is not None
    assert user.updated_at is not None


@pytest.mark.asyncio
async def test_user_timestamps(db_session: AsyncSession):
    """Test user timestamp fields."""
    user = User(name="John Doe", email="john@example.com")
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)

    created_at = user.created_at
    updated_at = user.updated_at

    # Update user
    user.name = "Jane Doe"
    await db_session.commit()
    await db_session.refresh(user)

    assert user.created_at == created_at
    assert user.updated_at >= updated_at


@pytest.mark.asyncio
async def test_query_user(db_session: AsyncSession):
    """Test querying users."""
    # Create users
    user1 = User(name="User 1", email="user1@example.com")
    user2 = User(name="User 2", email="user2@example.com")
    db_session.add(user1)
    db_session.add(user2)
    await db_session.commit()

    # Query users
    result = await db_session.execute(select(User))
    users = list(result.scalars().all())

    assert len(users) == 2
    assert {user.email for user in users} == {"user1@example.com", "user2@example.com"}
