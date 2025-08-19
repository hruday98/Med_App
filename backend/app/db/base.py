# Import all the models, so that Base has them before being
# imported by Alembic
from app.db.base_class import Base  # noqa
from app.models.user import User  # noqa
from app.models.profile import Profile  # noqa
from app.models.medication import Medication  # noqa
from app.models.schedule import Schedule  # noqa
from app.models.dose import Dose  # noqa
from app.models.adherence_log import AdherenceLog  # noqa