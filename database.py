from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# mysql+pymysql://<user>:<password>@<host>:<port>/<database>
#DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/student_mgmt"
DATABASE_URL = "postgresql+psycopg2://student_sms_user:dc4sPZJOPNOnaUyqlVEG1lnBAK9rnBNd@dpg-dcqaem88v5cc738istqg-a.oregon-postgres.render.com/student_sms"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
