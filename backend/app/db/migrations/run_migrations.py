import os
import sys
from pathlib import Path

# Add the parent directory to sys.path
sys.path.append(str(Path(__file__).parent.parent.parent.parent))

from alembic.config import Config
from alembic import command


def run_migrations():
    """Run migrations to head."""
    alembic_cfg = Config(os.path.join(os.path.dirname(__file__), "alembic.ini"))
    alembic_cfg.set_main_option("script_location", os.path.join(os.path.dirname(__file__), "alembic"))
    
    # Run the migration
    command.upgrade(alembic_cfg, "head")
    print("Migrations completed.")


if __name__ == "__main__":
    run_migrations()