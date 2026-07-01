import sqlite3

class Categoria:
    def __init__(self, db_name="tienda.db"):
        self.conn = sqlite3.connect(db_name, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self._crear_tablas()

    def _crear_tablas(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS categorias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT
        )
        """)
        self.conn.commit()

    def crear_categoria(self, nombre, descripcion):
        self.cursor.execute("INSERT INTO categorias (nombre, descripcion) VALUES (?, ?)", (nombre, descripcion))
        self.conn.commit()

    def editar_categoria(self, categoria_id, nombre, descripcion):
        self.cursor.execute("UPDATE categorias SET nombre=?, descripcion=? WHERE id=?",
                            (nombre, descripcion, categoria_id))
        self.conn.commit()

    def eliminar_categoria(self, categoria_id):
        self.cursor.execute("DELETE FROM categorias WHERE id=?", (categoria_id,))
        self.conn.commit()

    def listar_categorias(self):
        self.cursor.execute("SELECT * FROM categorias")
        return self.cursor.fetchall()
