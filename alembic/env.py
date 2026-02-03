from app.core.config import settings
from app.db.session import Base
from app.db.models.call import Call  # noqa
target_metadata = Base.metadata

config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)
