from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
# DATABASE_URL =  "mysql+pymysql://root:root@localhost:3306/library_m_s"
# DATABASE_USER = "postgresql+psycopg2://student_management_m6l8_user:HgHaytH0Hd7NfiOCwJUsddqX1JTBLrmM@dpg-dcce1vdbedkc73dsgatg-a.oregon-postgres.render.com/student_management_m6l8"
DATABASE_URL = "postgresql+psycopg2://library_management_system_2p4b_user:L1mL6BEk3XjNVybCKjkXgqHgQcBXxgTs@dpg-dcd4i5k9v7es738vrhr0-a.oregon-postgres.render.com/library_management_system_2p4b"
engine = create_engine(DATABASE_URL)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
