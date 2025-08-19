import pytest
import os
import subprocess
from unittest.mock import patch, MagicMock

from app.db.migrations.run_migrations import run_migrations
from app.db.migrations.create_initial_migration import create_initial_migration


def test_create_initial_migration():
    # Mock the alembic commands
    with patch("app.db.migrations.create_initial_migration.subprocess.run") as mock_run:
        mock_run.return_value = MagicMock(returncode=0)
        
        # Mock the os.path.exists function to return True for the versions directory
        with patch("app.db.migrations.create_initial_migration.os.path.exists") as mock_exists:
            mock_exists.return_value = True
            
            # Call the function
            result = create_initial_migration()
            
            # Verify the result
            assert result is True
            mock_run.assert_called_once()
            
            # Check that the alembic command was called with the correct arguments
            args = mock_run.call_args[0][0]
            assert "alembic" in args
            assert "revision" in args
            assert "--autogenerate" in args
            assert "-m" in args
            assert "initial" in args


def test_create_initial_migration_versions_dir_not_exists():
    # Mock the os.path.exists function to return False for the versions directory
    with patch("app.db.migrations.create_initial_migration.os.path.exists") as mock_exists:
        mock_exists.return_value = False
        
        # Mock the os.makedirs function
        with patch("app.db.migrations.create_initial_migration.os.makedirs") as mock_makedirs:
            # Mock the alembic commands
            with patch("app.db.migrations.create_initial_migration.subprocess.run") as mock_run:
                mock_run.return_value = MagicMock(returncode=0)
                
                # Call the function
                result = create_initial_migration()
                
                # Verify the result
                assert result is True
                mock_makedirs.assert_called_once()
                mock_run.assert_called_once()


def test_create_initial_migration_failure():
    # Mock the alembic commands to fail
    with patch("app.db.migrations.create_initial_migration.subprocess.run") as mock_run:
        mock_run.return_value = MagicMock(returncode=1)
        
        # Mock the os.path.exists function to return True for the versions directory
        with patch("app.db.migrations.create_initial_migration.os.path.exists") as mock_exists:
            mock_exists.return_value = True
            
            # Call the function
            result = create_initial_migration()
            
            # Verify the result
            assert result is False
            mock_run.assert_called_once()


def test_run_migrations():
    # Mock the alembic commands
    with patch("app.db.migrations.run_migrations.subprocess.run") as mock_run:
        mock_run.return_value = MagicMock(returncode=0)
        
        # Call the function
        result = run_migrations()
        
        # Verify the result
        assert result is True
        mock_run.assert_called_once()
        
        # Check that the alembic command was called with the correct arguments
        args = mock_run.call_args[0][0]
        assert "alembic" in args
        assert "upgrade" in args
        assert "head" in args


def test_run_migrations_failure():
    # Mock the alembic commands to fail
    with patch("app.db.migrations.run_migrations.subprocess.run") as mock_run:
        mock_run.return_value = MagicMock(returncode=1)
        
        # Call the function
        result = run_migrations()
        
        # Verify the result
        assert result is False
        mock_run.assert_called_once()