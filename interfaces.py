import streamlit as st
import pandas as pd
from pedido import Pedido
from informe import Informe
from factura import Factura
from categoria import Categoria

st.set_page_config(page_title="Tienda", layout="wide")

# 🎨 Estilos visuales
st.markdown(
    """
    <style>
    body, .stApp {
        background-color: #FFF8DC !important; /* amarillo pastel */
        color: black !important;
    }
    .stButton>button {
        background-color: #D2B48C !important; /* café pastel */
        color: black !important;
        border-radius: 8px;
        font-size: 18px;
        font-weight: bold;
        border: none !important;
        box-shadow: 2px 2px 6px rgba(0,0,0,0.2);
    }
    h1, h2, h3, h4, h5, h6, label, p, span {
        color: black !important;
    }
    div[data-testid="stTabs"] button {
        color: black !important;
        background-color: transparent !important;
        border: 2px solid transparent !important;
        font-size: 18px !important;
        font-weight: bold !important;
        border-radius: 10px !important;
        padding: 8px 20px !important;
        transition: 0.3s;
    }
    div[data-testid="stTabs"] button[aria-selected="true"] {
        background-color: #D2B48C !important;
        border: 2px solid #C19A6B !important;
        color: black !important;
    }
    div[data-testid="stTabs"] button:hover {
        border: 2px solid #D2B48C !important;
        background-color: #F5DEB3 !important;
        color: black !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# 🧩 Instancias de las clases
pedido = Pedido()
informe = Informe()
factura = Factura()
categoria = Categoria()

# 🧭 Menú principal con pestañas
st.title("Menú de Navegación")
tabs = st.tabs(["Pedidos", "Informes", "Facturas", "Categorías"])

# 📦 Pedidos
with tabs[0]:
    st.header("Gestión de Pedidos")

    nombre_producto = st.text_input("Nombre del producto")
    descripcion = st.text_area("Descripción del producto")
    cantidad = st.number_input("Cantidad", min_value=1)
    precio = st.number_input("Precio unitario", min_value=0.0)
    metodo_pago = st.selectbox("Método de pago", ["Efectivo", "Tarjeta", "Transferencia"])

    if st.button("Registrar Pedido"):
        if nombre_producto.strip() == "":
            st.warning("Por favor, completa el nombre del producto.")
        else:
            st.success(pedido.registrar_pedido(nombre_producto, descripcion, cantidad, precio, metodo_pago))


    st.subheader("Pedidos registrados")
    pedidos = pedido.listar_pedidos()
    if pedidos:
        df = pd.DataFrame(pedidos, columns=["ID", "Nombre", "Descripción", "Cantidad", "Precio", "Método de pago", "Fecha"])
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No hay pedidos registrados todavía.")

# 📊 Informes
with tabs[1]:
    st.header("Informe Diario")

    ingresos = informe.ingresos_diarios()
    st.write(f"Ingresos de hoy: ${ingresos}")

    st.subheader("Ingresos por método de pago")
    ingresos_metodo = informe.ingresos_por_metodo_pago()
    if ingresos_metodo:
        df = pd.DataFrame(ingresos_metodo, columns=["Método de pago", "Total"])
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No hay ingresos registrados hoy.")


# 🧾 Facturas
with tabs[2]:
    st.header("Facturación")
    subtotal = st.number_input("Subtotal", min_value=0.0)
    if st.button("Generar Factura"):
        f = factura.generar_factura(subtotal)
        st.success(f"Factura generada: Subtotal {f['subtotal']} | Impuestos {f['impuestos']} | Total {f['total']}")
    st.subheader("Historial de Facturas")
    for f in factura.historial_facturas():
        st.write(f)

# 🏷️ Categorías
with tabs[3]:
    st.header("Categorías")
    nombre = st.text_input("Nombre de categoría")
    descripcion = st.text_input("Descripción")
    if st.button("Crear Categoría"):
        categoria.crear_categoria(nombre, descripcion)
        st.success("Categoría creada.")
    st.subheader("Listado de Categorías")
    for c in categoria.listar_categorias():
        st.write(c)
