"""Create all database tables.  Usage: python -m scripts.init_database"""


from app.database import Base, engine
from app import db_models

print("Initializing Enterprise 360 database...")

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")
