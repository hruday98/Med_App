import os
import sys
from pathlib import Path

# Add the parent directory to sys.path
sys.path.append(str(Path(__file__).parent.parent.parent.parent))

from alembic.config import Config
from alembic import command


def create_initial_migration():
    """Create an initial migration."""
    alembic_cfg = Config(os.path.join(os.path.dirname(__file__), "alembic.ini"))
    alembic_cfg.set_main_option("script_location", os.path.join(os.path.dirname(__file__), "alembic"))
    
    # Create the versions directory if it doesn't exist
    versions_path = os.path.join(os.path.dirname(__file__), "alembic", "versions")
    os.makedirs(versions_path, exist_ok=True)
    
    # Create the initial migration
    command.revision(alembic_cfg, autogenerate=True, message="Initial migration")
    print("Initial migration created.")


if __name__ == "__main__":
    create_initial_migration()