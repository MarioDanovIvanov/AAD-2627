from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Base de datos SQLite en la carpeta del proyecto (la misma de tema 2)
engine = create_engine("sqlite:///instituto.db", echo=False)

# Fábrica de sesiones: cada Session() es una "conversación" con la BD
Session = sessionmaker(bind=engine)
