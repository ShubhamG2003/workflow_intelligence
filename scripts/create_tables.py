from backend.database import engine
from backend.models.entities import Base

print("Creating database tables...")

Base.metadata.create_all(bind=engine)

print("Tables created successfully.")