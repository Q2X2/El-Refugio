import sqlite3
from datetime import datetime

class Pago:
    def __init__(self, db_name="tienda.db"):
        self.conn = sqlite3.connect(db_name, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self._crear_tablas()

    def _crear_tablas(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS pagos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            metodo TEXT NOT NULL,
            monto REAL NOT NULL,
            fecha TEXT NOT NULL
        )
        """)
        self.conn.commit()

    def registrar_pago(self, metodo, monto):
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.cursor.execute("INSERT INTO pagos (metodo, monto, fecha) VALUES (?, ?, ?)", (metodo, monto, fecha))
        self.conn.commit()
        return f"Pago registrado: {metodo} - {monto}"

    def listar_pagos(self):
        self.cursor.execute("SELECT * FROM pagos")
        return self.cursor.fetchall()
