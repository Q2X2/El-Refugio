import sqlite3
from datetime import datetime

class Informe:
    def __init__(self):
        self.conn = sqlite3.connect("tienda.db")
        self.cursor = self.conn.cursor()

    def ingresos_diarios(self):
        fecha_hoy = datetime.now().strftime("%Y-%m-%d")
        self.cursor.execute("SELECT SUM(cantidad * precio) FROM pedidos WHERE fecha LIKE ?", (f"{fecha_hoy}%",))
        total = self.cursor.fetchone()[0]
        return total if total else 0.0

    def ingresos_por_metodo_pago(self):
        fecha_hoy = datetime.now().strftime("%Y-%m-%d")
        self.cursor.execute("""
            SELECT metodo_pago, SUM(cantidad * precio)
            FROM pedidos
            WHERE fecha LIKE ?
            GROUP BY metodo_pago
        """, (f"{fecha_hoy}%",))
        return self.cursor.fetchall()
