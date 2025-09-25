from fastapi import FastAPI, HTTPException
from sqlmodel import Session, select
from models import Usuario, Libro
from db import engine, create_db_and_tables

app = FastAPI(title="API CRUD Completa - Usuarios y Libros")


create_db_and_tables()

# ---------------- CRUD USUARIOS ----------------
@app.post("/usuarios/", response_model=Usuario)
def crear_usuario(usuario: Usuario):
    with Session(engine) as session:
        session.add(usuario)
        session.commit()
        session.refresh(usuario)
        return usuario

@app.get("/usuarios/", response_model=list[Usuario])
def listar_usuarios():
    with Session(engine) as session:
        return session.exec(select(Usuario)).all()

@app.get("/usuarios/{usuario_id}", response_model=Usuario)
def obtener_usuario(usuario_id: int):
    with Session(engine) as session:
        usuario = session.get(Usuario, usuario_id)
        if not usuario:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        return usuario

@app.put("/usuarios/{usuario_id}", response_model=Usuario)
def actualizar_usuario(usuario_id: int, datos: Usuario):
    with Session(engine) as session:
        usuario = session.get(Usuario, usuario_id)
        if not usuario:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        usuario.nombre = datos.nombre
        usuario.email = datos.email
        session.add(usuario)
        session.commit()
        session.refresh(usuario)
        return usuario

@app.delete("/usuarios/{usuario_id}")
def eliminar_usuario(usuario_id: int):
    with Session(engine) as session:
        usuario = session.get(Usuario, usuario_id)
        if not usuario:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        session.delete(usuario)
        session.commit()
        return {"detail": "Usuario eliminado"}


# ---------------- CRUD LIBROS ----------------
@app.post("/libros/", response_model=Libro)
def crear_libro(libro: Libro):
    with Session(engine) as session:
        session.add(libro)
        session.commit()
        session.refresh(libro)
        return libro

@app.get("/libros/", response_model=list[Libro])
def listar_libros():
    with Session(engine) as session:
        return session.exec(select(Libro)).all()

@app.get("/libros/{libro_id}", response_model=Libro)
def obtener_libro(libro_id: int):
    with Session(engine) as session:
        libro = session.get(Libro, libro_id)
        if not libro:
            raise HTTPException(status_code=404, detail="Libro no encontrado")
        return libro

@app.put("/libros/{libro_id}", response_model=Libro)
def actualizar_libro(libro_id: int, datos: Libro):
    with Session(engine) as session:
        libro = session.get(Libro, libro_id)
        if not libro:
            raise HTTPException(status_code=404, detail="Libro no encontrado")
        libro.titulo = datos.titulo
        libro.autor = datos.autor
        session.add(libro)
        session.commit()
        session.refresh(libro)
        return libro

@app.delete("/libros/{libro_id}")
def eliminar_libro(libro_id: int):
    with Session(engine) as session:
        libro = session.get(Libro, libro_id)
        if not libro:
            raise HTTPException(status_code=404, detail="Libro no encontrado")
        session.delete(libro)
        session.commit()
        return {"detail": "Libro eliminado"}
