from sqlmodel import Session, create_engine

engine = create_engine("postgresql+psycopg://postgres:Akash8904@Localhost:5432/training_db")

def get_session():
    with Session(engine) as session:
        yield session