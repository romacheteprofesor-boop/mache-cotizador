import streamlit as st
from datetime import datetime, timedelta

# Configuración de la página (estética móvil)
st.set_page_config(page_title="Mache Plugs Cotizador", page_icon="💎")

st.title("💎 Mache Plugs")
st.subheader("Sistema de Cotización")

# Lógica de precios corregida (mismo que la versión PC)
def obtener_precio_par(estilo, m):
    if estilo in ["Mate/Glitter/Holo", "Impreso Encapsulado", "Diseño de Color"]:
        if m <= 20: return 160
        if m <= 30: return 200
        if m <= 40: return 240
        if m <= 50: return 280
        return 500
    elif estilo == "Plugs Lisos":
        if m <= 20: return 140
        if m <= 30: return 180
        if m <= 40: return 220
        if m <= 50: return 280
        return 500
    elif estilo == "Túneles":
        if m <= 20: return 180
        if m <= 30: return 220
        if m <= 40: return 260
        if m <= 50: return 300
        return 600
    elif estilo == "Túneles Maya":
        if m <= 20: return 220
        if m <= 30: return 260
        if m <= 40: return 300
        if m <= 50: return 340
        return 600
    elif estilo == "Óvalos/Gotas":
        if m <= 20: return 200
        if m <= 30: return 240
        if m <= 40: return 280
        if m <= 50: return 320
        return 600
    elif estilo == "Corazones":
        if m <= 20: return 200
        if m <= 30: return 240
        if m <= 40: return 280
        if m <= 50: return 300
        return 600
    elif estilo == "Diorama": return 450
    elif estilo == "Fat Caps": return 260 if m <= 30 else 300
    elif estilo in ["Especiales", "Realistas"]: return 500
    return 0

def calcular_entrega(oferta):
    dias = 10 if oferta else 5
    fecha = datetime.now()
    cont = 0
    while cont < dias:
        fecha += timedelta(days=1)
        if fecha.weekday() < 5: cont += 1
    return fecha.strftime("%d/%m/%Y"), dias

# --- INTERFAZ ---
if 'carrito' not in st.session_state:
    st.session_state.carrito = []

with st.expander("👤 Datos del Cliente", expanded=True):
    cliente = st.text_input("Nombre del Cliente")

with st.form("Agregar Pieza"):
    estilo = st.selectbox("Estilo", [
        "Plugs Lisos", "Mate/Glitter/Holo", "Impreso Encapsulado", 
        "Diseño de Color", "Túneles", "Túneles Maya", "Diorama", 
        "Óvalos/Gotas", "Corazones", "Fat Caps", "Especiales", "Realistas"
    ])
    medida = st.number_input("Medida (mm)", min_value=10, max_value=100, value=20)
    tipo = st.radio("Cantidad", ["Individual", "Par"], horizontal=True)
    
    if st.form_submit_button("➕ Agregar al pedido"):
        p_par = obtener_precio_par(estilo, medida)
        p_final = p_par if tipo == "Par" else (p_par / 2)
        st.session_state.carrito.append({
            "estilo": estilo, "medida": medida, "tipo": tipo, "precio": p_final
        })

# Mostrar Carrito
if st.session_state.carrito:
    st.write("---")
    st.write("### 🛒 Resumen del Pedido")
    total = 0
    for i, p in enumerate(st.session_state.carrito):
        col1, col2 = st.columns([3, 1])
        col1.write(f"**{p['tipo']}** {p['estilo']} ({p['medida']}mm)")
        col2.write(f"${p['precio']:.2f}")
        total += p['precio']

    st.write(f"## TOTAL: ${total:.2f}")
    
    anticipo = st.number_input("Anticipo $", min_value=0.0, value=0.0)
    oferta = st.checkbox("¿Es pedido de oferta? (10 días hábiles)")
    
    if st.button("🗑️ Limpiar Todo"):
        st.session_state.carrito = []
        st.rerun()

    # Botón de Generar Ticket
    if st.button("📄 Generar Ticket Final"):
        fecha_e, d = calcular_entrega(oferta)
        ticket = f"""
MACHE PLUGS - TICKET
====================
CLIENTE: {cliente}
FECHA: {datetime.now().strftime('%d/%m/%Y')}
--------------------
DETALLE:
"""
        for p in st.session_state.carrito:
            ticket += f"{p['tipo']} {p['estilo']} {p['medida']}mm: ${p['precio']:.2f}\n"
            
        ticket += f"""--------------------
TOTAL:    ${total:.2f}
ANTICIPO: ${anticipo:.2f}
RESTO:    ${total - anticipo:.2f}
====================
ENTREGA: {fecha_e}
({d} días hábiles)
¡Gracias por tu compra!
"""
        st.text_area("Copia el ticket o tómale captura:", ticket, height=300)
        st.download_button("📥 Descargar Ticket (.txt)", ticket, file_name=f"Ticket_{cliente}.txt")
