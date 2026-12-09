import os
from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Load environment variable
load_dotenv()

driver = os.getenv("DB_DRIVER")
username = os.getenv("DB_USERNAME")
password = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST")
port = os.getenv("DB_PORT")
database = os.getenv("DB_DATABASE")


DATABASE_URL = f"{driver}://{username}:{password}{host}:{port}/{database}"
DATABASE_URL = "postgresql+psycopg2://student_management_cdyf_user:Zz8NDp5XfN3hBLjQC5wVsMPzMyzBm5iB@dpg-dccf57mtlv9c73ct8u50-a.oregon-postgres.render.com/student_management_cdyf"

engine = create_engine(DATABASE_URL)
sessionLocal = sessionmaker(autocommit = False, autoflush=False, bind=engine)
Base = declarative_base()

# print(DATABASE_URL)
