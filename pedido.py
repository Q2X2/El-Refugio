import sqlite3
from datetime import datetime

class Pedido:
    def __init__(self):
        self.conn = sqlite3.connect("tienda.db")
        self.cursor = self.conn.cursor()
        self.crear_tabla()

    def crear_tabla(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS pedidos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT, 
                cantidad INTEGER NOT NULL,
                precio REAL NOT NULL,
                metodo_pago TEXT NOT NULL,
                fecha TEXT NOT NULL
            )
        """)
        self.conn.commit()


    def registrar_pedido(self, nombre, descripcion, cantidad, precio, metodo_pago):
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.cursor.execute(
            "INSERT INTO pedidos (nombre, descripcion, cantidad, precio, metodo_pago, fecha) VALUES (?, ?, ?, ?, ?, ?)",
            (nombre, descripcion, cantidad, precio, metodo_pago, fecha)
        )
        self.conn.commit()
        return f"Pedido registrado: {nombre} ({cantidad} unidades a ${precio}, pago en {metodo_pago})"

    def listar_pedidos(self):
        self.cursor.execute("SELECT * FROM pedidos ORDER BY fecha DESC")
        return self.cursor.fetchall()

    def ingresos_diarios(self):
        fecha_hoy = datetime.now().strftime("%Y-%m-%d")
        self.cursor.execute("SELECT SUM(cantidad * precio) FROM pedidos WHERE fecha LIKE ?", (f"{fecha_hoy}%",))
        total = self.cursor.fetchone()[0]
        return total if total else 0.0
