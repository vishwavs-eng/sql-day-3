import os
from dotenv import load_dotenv
from task3_models import Base

load_dotenv()

config.set_main_option("sqlalchemy.url", os.getenv("DATABASE_URL"))
target_metadata = Base.metadata
