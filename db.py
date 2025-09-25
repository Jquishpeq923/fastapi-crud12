from sqlmodel import create_engine, SQLModel

# Tu URL de RDS PostgreSQL
DATABASE_URL = "postgresql://postgres:Patito1234@database-1.ci9wgi2msaiq.us-east-1.rds.amazonaws.com:5432/myapi_db"

# Crear engine de conexión
engine = create_engine(DATABASE_URL, echo=True)

# Función para crear tablas automáticamente
def create_db_and_tables():
    from models import Usuario, Libro
    SQLModel.metadata.create_all(engine)
