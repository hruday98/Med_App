import pytest
from sqlalchemy.orm import Session

from app.crud.crud_user import crud_user
from app.models.user import User
from app.core.security import verify_password


def test_create_user(db: Session):
    email = "test@example.com"
    password = "password123"
    full_name = "Test User"
    user_in = {
        "email": email,
        "password": password,
        "full_name": full_name,
    }
    user = crud_user.create(db, obj_in=user_in)
    assert user.email == email
    assert user.full_name == full_name
    assert hasattr(user, "hashed_password")
    assert user.hashed_password != password
    assert verify_password(password, user.hashed_password)


def test_authenticate_user(db: Session):
    email = "auth_test@example.com"
    password = "password123"
    user_in = {
        "email": email,
        "password": password,
        "full_name": "Auth Test User",
    }
    user = crud_user.create(db, obj_in=user_in)
    
    authenticated_user = crud_user.authenticate(db, email=email, password=password)
    assert authenticated_user
    assert authenticated_user.email == email


def test_not_authenticate_user_with_wrong_password(db: Session):
    email = "auth_wrong_test@example.com"
    password = "password123"
    user_in = {
        "email": email,
        "password": password,
        "full_name": "Auth Wrong Test User",
    }
    user = crud_user.create(db, obj_in=user_in)
    
    authenticated_user = crud_user.authenticate(db, email=email, password="wrong_password")
    assert authenticated_user is None


def test_get_user(db: Session):
    email = "get_test@example.com"
    password = "password123"
    user_in = {
        "email": email,
        "password": password,
        "full_name": "Get Test User",
    }
    created_user = crud_user.create(db, obj_in=user_in)
    
    user = crud_user.get(db, id=created_user.id)
    assert user
    assert user.email == email
    assert user.id == created_user.id


def test_get_user_by_email(db: Session):
    email = "get_email_test@example.com"
    password = "password123"
    user_in = {
        "email": email,
        "password": password,
        "full_name": "Get Email Test User",
    }
    created_user = crud_user.create(db, obj_in=user_in)
    
    user = crud_user.get_by_email(db, email=email)
    assert user
    assert user.email == email
    assert user.id == created_user.id


def test_update_user(db: Session):
    email = "update_test@example.com"
    password = "password123"
    user_in = {
        "email": email,
        "password": password,
        "full_name": "Update Test User",
    }
    created_user = crud_user.create(db, obj_in=user_in)
    
    new_full_name = "Updated Test User"
    user_update = {
        "full_name": new_full_name,
    }
    updated_user = crud_user.update(db, db_obj=created_user, obj_in=user_update)
    assert updated_user.full_name == new_full_name
    assert updated_user.email == email
    assert verify_password(password, updated_user.hashed_password)


def test_update_user_password(db: Session):
    email = "update_pwd_test@example.com"
    password = "password123"
    user_in = {
        "email": email,
        "password": password,
        "full_name": "Update Password Test User",
    }
    created_user = crud_user.create(db, obj_in=user_in)
    
    new_password = "new_password123"
    user_update = {
        "password": new_password,
    }
    updated_user = crud_user.update(db, db_obj=created_user, obj_in=user_update)
    assert updated_user.email == email
    assert verify_password(new_password, updated_user.hashed_password)
    assert not verify_password(password, updated_user.hashed_password)