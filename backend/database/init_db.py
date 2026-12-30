from backend.database.connection import Base, engine
from backend.models import tables


def initialize_database():
    Base.metadata.create_all(bind=engine)
    print("Database tables initialized successfully.")


if __name__ == "__main__":
    initialize_database()
