# from app.models.database import engine
# from app.models.scan_model import Base 
# from app.models.user_model import User
# # This will create all tables defined in your models
# Base.metadata.create_all(bind=engine)

# print("Tables created successfully!")

# backend/create_tables.py

from app.models.database import engine
from app.models.scan_model import Base as ScanBase
from app.models.user_model import Base as UserBase

# Create all tables defined in your models
# This ensures both scan_history and users tables are created
ScanBase.metadata.create_all(bind=engine)
UserBase.metadata.create_all(bind=engine)

print("Tables created successfully!")