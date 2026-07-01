import sqlite3
from datetime import datetime

class Factura:
    def __init__(self, db_name="tienda.db"):
        self.conn = sqlite3.connect(db_name, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self._crear_tablas()

    def _crear_tablas(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS facturas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subtotal REAL NOT NULL,
            impuestos REAL NOT NULL,
            total REAL NOT NULL,
            fecha TEXT NOT NULL
        )
        """)
        self.conn.commit()

    def generar_factura(self, subtotal, impuesto_porcentaje=0.19):
        impuestos = subtotal * impuesto_porcentaje
        total = subtotal + impuestos
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.cursor.execute("INSERT INTO facturas (subtotal, impuestos, total, fecha) VALUES (?, ?, ?, ?)",
                            (subtotal, impuestos, total, fecha))
        self.conn.commit()
        return {"subtotal": subtotal, "impuestos": impuestos, "total": total, "fecha": fecha}

    def historial_facturas(self):
        self.cursor.execute("SELECT * FROM facturas")
        return self.cursor.fetchall()
