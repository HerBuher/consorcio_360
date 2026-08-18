import streamlit as st
import pandas as pd
import datetime

st.set_page_config(
    page_title="Consorcio 360 - Gestión Integral & Autonomía",
    page_icon="🏢",
    layout="wide",
)

# Estilos visuales optimizados
st.markdown(
    """
    <style>
    .main-header { font-size: 2.2rem; color: #1E3A8A; font-weight: 700; }
    .sub-header { font-size: 1.4rem; color: #374151; font-weight: 600; }
    .metric-card { background-color: #F3F4F6; padding: 20px; border-radius: 10px; border-left: 5px solid #2563EB; }
    </style>
""",
    unsafe_allow_html=True,
)

st.markdown(
    '<p class="main-header">🏢 Consorcio 360: Plataforma de Gestión y Autonomía</p>',
    unsafe_allow_html=True,
)
st.markdown(
    "Sistema inteligente para administración de expensas, marketplace de servicios y optimización energética (Célula Raíz)."
)

# Menú lateral de navegación
menu = st.sidebar.selectbox(
    "Menú Principal",
    [
        "Panel General",
        "Gestión de Expensas",
        "Marketplace de Servicios",
        "Independencia Energética (Célula Raíz)",
    ],
)

if menu == "Panel General":
    st.markdown(
        '<p class="sub-header">Estado General del Ecosistema</p>',
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(
            label="Edificios Conectados", value="12", delta="+2 este mes"
        )
    with col2:
        st.metric(label="Ahorro Energético Promedio", value="42%", delta="12.5%")
    with col3:
        st.metric(
            label="Eficiencia de Cobranza", value="94.8%", delta="+1.2%"
        )

    st.divider()
    st.info(
        "💡 **Estado del Sistema:** Todos los módulos operativos bajo arquitectura aislada y lista para despliegue."
    )

elif menu == "Gestión de Expensas":
    st.markdown(
        '<p class="sub-header">Módulo de Liquidación y Cobranzas</p>',
        unsafe_allow_html=True,
    )

    unidad = st.text_input("Unidad Funcional (Ej: 4B)", "1A")
    propietario = st.text_input("Nombre del Propietario", "Hernán Mabiglia")
    monto_base = st.number_input("Expensa Ordinaria ($)", value=45000.0)
    fondo_reserva = st.number_input("Fondo de Reserva ($)", value=5000.0)

    if st.button("Generar Liquidación"):
        total = monto_base + fondo_reserva
        st.success(
            f"Liquidación generada con éxito para la unidad {unidad}. Total a abonar: ${total:,.2f}"
        )

elif menu == "Marketplace de Servicios":
    st.markdown(
        '<p class="sub-header">Marketplace Estilo Rappi para Consorcios</p>',
        unsafe_allow_html=True,
    )

    servicios = {
        "Mantenimiento Preventivo de Ascensores": "$15,000",
        "Limpieza de Tanques (Dique Doméstico)": "$25,000",
        "Control de Plagas y Desinfección": "$12,000",
        "Instalación de Panel Solar & Micro-inversor": "$180,000",
    }

    for servicio, precio in servicios.items():
        col_a, col_b, col_c = st.columns([3, 1, 1])
        with col_a:
            st.write(f"**{servicio}**")
        with col_b:
            st.write(f"{precio}")
        with col_c:
            if st.button(f"Contratar", key=servicio):
                st.toast(f"Servicio '{servicio}' solicitado correctamente.")

elif menu == "Independencia Energética (Célula Raíz)":
    st.markdown(
        '<p class="sub-header">Control Térmico e Hídrico - Célula Raíz</p>',
        unsafe_allow_html=True,
    )

    st.write(
        "Monitoreo en tiempo real del ahorro basado en láminas térmicas, burletes, paneles solares y dique doméstico."
    )

    consumo_kwh = st.slider("Consumo eléctrico mensual base (kWh)", 100, 1000, 350)
    ahorro_estimado = consumo_kwh * 0.45 * 273.31

    st.markdown(
        f"""
        <div class="metric-card">
            <h3>Estimación de Ahorro con Célula Raíz</h3>
            <p>Ahorro energético proyectado: <b>${ahorro_estimado:,.2f}</b> frente al costo base de referencia.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.sidebar.divider()
st.sidebar.text("Consorcio 360 v1.0.0")
