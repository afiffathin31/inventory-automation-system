from sqlalchemy import create_engine

DATABASE_URL = "postgresql://inventory_user:password123@localhost:5432/inventory_system"

engine = create_engine(DATABASE_URL)