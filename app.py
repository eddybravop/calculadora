import base64
import os
import urllib.parse
import pandas as pd
import plotly.express as px
import streamlit as st

# 1. Configuración de la página e Identidad de Marca
st.set_page_config(
    page_title="Calculadora de Plusvalía | Llave Dorada Inmobiliaria",
    page_icon="🔑",
    layout="wide",
)


# Función para cargar y codificar el logo a Base64
def cargar_logo_base64():
    posibles_archivos = ["Logo.jpg", "logo.jpg", "Logo.png", "logo.png"]
    for archivo in posibles_archivos:
        if os.path.exists(archivo):
            try:
                with open(archivo, "rb") as image_file:
                    encoded = base64.b64encode(image_file.read()).decode()
                    ext = "png" if archivo.endswith(".png") else "jpeg"
                    return f'<img src="data:image/{ext};base64,{encoded}" class="app-logo" alt="Llave Dorada Inmobiliaria Logo">'
            except Exception:
                pass

    svg_fallback = """
    <svg class="app-logo-svg" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
        <circle cx="50" cy="50" r="48" fill="#1B365D" stroke="#D4AF37" stroke-width="3"/>
        <text x="50%" y="55%" dominant-baseline="middle" text-anchor="middle" font-size="42">🔑</text>
    </svg>
    """
    return svg_fallback


logo_html = cargar_logo_base64()

# Estilo personalizado en CSS con tonos Dorados corporativos
st.markdown(
    f"""
    <style>
    /* Fondo principal de la aplicación en tono Dorado Suave / Champagne */
    html, body, [data-testid="stAppViewContainer"] {{
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif !important;
        background-color: #FAF4E6 !important;
    }}

    /* Fondo de la barra lateral (Sidebar) */
    [data-testid="stSidebar"] {{
        background-color: #F3E8CE !important;
    }}

    /* Tarjetas de Métricas */
    div[data-testid="stMetric"] {{
        background-color: #FFFDF7 !important;
        border: 1px solid #D4AF37 !important;
        padding: 15px !important;
        border-radius: 10px !important;
        box-shadow: 0px 2px 6px rgba(212, 175, 55, 0.2) !important;
    }}

    /* Fondo del Header Principal */
    .header-container {{
        display: flex;
        align-items: center;
        gap: 20px;
        margin-bottom: 20px;
        background-color: #FFFDF7;
        padding: 18px 25px;
        border-radius: 12px;
        box-shadow: 0px 4px 12px rgba(212, 175, 55, 0.2);
        border-left: 6px solid #D4AF37;
        border-right: 1px solid #E6D5A7;
    }}
    
    .app-logo {{
        width: 90px;
        height: 90px;
        border-radius: 50%;
        object-fit: cover;
        border: 2px solid #D4AF37;
        box-shadow: 0px 4px 8px rgba(0,0,0,0.12);
    }}

    .app-logo-svg {{
        width: 90px;
        height: 90px;
        filter: drop-shadow(0px 4px 8px rgba(0,0,0,0.12));
    }}

    .main-header {{
        color: #1B365D;
        font-weight: 700;
        margin: 0;
        font-size: 1.9rem;
        line-height: 1.2;
    }}
    
    .sub-header {{
        color: #B8860B;
        font-weight: 600;
        margin-top: 4px;
        margin-bottom: 0;
        font-size: 1.15rem;
    }}

    .stButton>button {{
        background-color: #1B365D;
        color: #FFFFFF;
        border-radius: 8px;
        border: 1px solid #D4AF37;
        font-weight: 600;
        width: 100%;
        padding: 10px;
        transition: all 0.3s ease;
    }}
    
    .stButton>button:hover {{
        background-color: #D4AF37;
        color: #1B365D;
        border: 1px solid #1B365D;
    }}

    /* Estilo del Botón Flotante de WhatsApp */
    .btn-whatsapp {{
        display: inline-block;
        background-color: #25D366;
        color: white !important;
        text-decoration: none !important;
        font-weight: 700;
        padding: 12px 24px;
        border-radius: 10px;
        box-shadow: 0px 4px 10px rgba(37, 211, 102, 0.35);
        font-size: 1rem;
        text-align: center;
        transition: all 0.3s ease;
        margin-top: 10px;
    }}

    .btn-whatsapp:hover {{
        background-color: #1EBE57;
        box-shadow: 0px 6px 14px rgba(37, 211, 102, 0.5);
        transform: translateY(-2px);
    }}
    </style>
""",
    unsafe_allow_html=True,
)

# Header principal con Logo y Título
st.markdown(
    f"""
    <div class="header-container">
        {logo_html}
        <div>
            <h1 class="main-header">Calculadora Interactiva de Plusvalía y Costo por m²</h1>
            <h3 class="sub-header">Cuenca, Ecuador — Llave Dorada Inmobiliaria</h3>
        </div>
    </div>
""",
    unsafe_allow_html=True,
)

st.write(
    "Estime el valor aproximado por metro cuadrado y la proyección de crecimiento del patrimonio de su inmueble en la ciudad de Cuenca y sus parroquias."
)
st.markdown("---")

# 2. Base de Datos Referencial de Sectores y Parroquias en Cuenca
datos_sectores = {
    "Sector / Zona": [
        "Ordoñez Lasso / Puertas del Sol",
        "Challuabamba",
        "San Joaquín",
        "Río Amarillo",
        "Narancay",
        "Ricaurte",
        "Baños",
        "Monay / El Vergel",
        "Centro Histórico",
        "Tarqui",
        "Cumbe",
        "Victoria del Portete",
    ],
    "Precio_Base_m2_Terreno": [
        450,
        280,
        220,
        250,
        180,
        160,
        200,
        320,
        500,
        80,
        55,
        60,
    ],
    "Precio_Base_m2_Construccion": [
        1100,
        950,
        850,
        900,
        800,
        750,
        820,
        1000,
        1200,
        750,
        700,
        720,
    ],
    "Tasa_Plusvalia_Anual": [
        0.045,
        0.050,
        0.040,
        0.042,
        0.038,
        0.035,
        0.039,
        0.043,
        0.030,
        0.038,
        0.035,
        0.036,
    ],
}

df_sectores = pd.DataFrame(datos_sectores)

# 3. Interfaz de Entradas de Usuario (Barra Lateral)
st.sidebar.header("📋 Datos de la Propiedad")

sector_seleccionado = st.sidebar.selectbox(
    "Seleccione el Sector de Cuenca / Parroquia:", df_sectores["Sector / Zona"]
)

tipo_inmueble = st.sidebar.radio(
    "Tipo de Inmueble:", ["Casa / Villa", "Departamento", "Terreno / Quinta"]
)

if tipo_inmueble == "Terreno / Quinta":
    area_terreno = st.sidebar.number_input(
        "Área del Terreno (m²):", min_value=1.0, value=500.0, step=50.0
    )
    area_construccion = 0.0
elif tipo_inmueble == "Departamento":
    area_terreno = 0.0
    area_construccion = st.sidebar.number_input(
        "Área Útil del Departamento (m²):", min_value=1.0, value=90.0, step=5.0
    )
else:  # Casa / Villa
    area_terreno = st.sidebar.number_input(
        "Área del Terreno (m²):", min_value=0.0, value=250.0, step=10.0
    )
    area_construccion = st.sidebar.number_input(
        "Área de Construcción (m²):", min_value=0.0, value=160.0, step=10.0
    )

anios_proyeccion = st.sidebar.slider(
    "Horizonte de Proyección (Años):", min_value=1, max_value=10, value=5
)

# 4. Lógica del Algoritmo de Cálculo
info_sector = df_sectores[df_sectores["Sector / Zona"] == sector_seleccionado].iloc[0]

costo_base_m2_terreno = info_sector["Precio_Base_m2_Terreno"]
costo_base_m2_const = info_sector["Precio_Base_m2_Construccion"]
tasa_plusvalia = info_sector["Tasa_Plusvalia_Anual"]

valor_terreno = area_terreno * costo_base_m2_terreno
valor_construccion = area_construccion * costo_base_m2_const
valor_actual_total = valor_terreno + valor_construccion

area_total_ref = (
    area_terreno if tipo_inmueble == "Terreno / Quinta" else area_construccion
)
costo_promedio_m2 = (
    valor_actual_total / area_total_ref if area_total_ref > 0 else 0
)

valor_futuro_total = valor_actual_total * ((1 + tasa_plusvalia) ** anios_proyeccion)
ganancia_plusvalia = valor_futuro_total - valor_actual_total

# 5. Despliegue de Resultados Métricos
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Valor Estimado Actual",
        value=f"${valor_actual_total:,.2f}",
        delta=f"Promedio: ${costo_promedio_m2:,.0f} /m²",
    )

with col2:
    st.metric(
        label=f"Valor Proyectado a {anios_proyeccion} Años",
        value=f"${valor_futuro_total:,.2f}",
        delta=f"+ ${ganancia_plusvalia:,.2f} (+{(ganancia_plusvalia/valor_actual_total)*100:.1f}%)"
        if valor_actual_total > 0
        else "0",
    )

with col3:
    st.metric(
        label="Tasa Estimada de Plusvalía",
        value=f"{tasa_plusvalia * 100:.1f} % anual",
        delta="Histórico de la zona",
    )

st.markdown("---")

# 6. Gráfico Interactivo de Evolución Temporal
st.subheader("📈 Proyección del Valor del Inmueble en el Tiempo")

años = list(range(0, anios_proyeccion + 1))
valores_años = [valor_actual_total * ((1 + tasa_plusvalia) ** t) for t in años]

df_chart = pd.DataFrame({"Año": años, "Valor Proyectado ($USD)": valores_años})

fig = px.line(
    df_chart,
    x="Año",
    y="Valor Proyectado ($USD)",
    markers=True,
    title=f"Evolución Estimada del Patrimonio en {sector_seleccionado}",
)
fig.update_traces(line_color="#1B365D", marker_color="#D4AF37", marker_size=8)
fig.update_layout(
    font_family="Segoe UI, sans-serif",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="#FFFFFF",
    xaxis=dict(gridcolor="#E5E7EB"),
    yaxis=dict(gridcolor="#E5E7EB"),
    margin=dict(l=20, r=20, t=40, b=20),
)
st.plotly_chart(fig, use_container_width=True)

with st.expander("📊 Ver Tabla de Referencia de Precios por Sector / Parroquia"):
    df_display = df_sectores.copy()
    df_display["Tasa_Plusvalia_Anual"] = (
        df_display["Tasa_Plusvalia_Anual"] * 100
    ).map("{:.1f}%".format)
    df_display.columns = [
        "Sector / Parroquia",
        "Terreno ($/m²)",
        "Construcción ($/m²)",
        "Plusvalía Anual Est.",
    ]
    st.dataframe(df_display, use_container_width=True)

# 7. Formulario de Captación de Clientes Potenciales + Integración WhatsApp
st.markdown("---")
st.subheader("📩 ¿Desea recibir un Reporte Comercial Detallado y Técnico?")
st.write(
    "Déjenos sus datos para enviarle un informe oficial con análisis de mercado firmado por un especialista de **Llave Dorada Inmobiliaria**."
)

with st.form("form_lead"):
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        nombre = st.text_input("Nombre Completo:")
        email = st.text_input("Correo Electrónico:")
    with col_f2:
        telefono = st.text_input("Teléfono / WhatsApp:")
        interes = st.selectbox(
            "¿Su objetivo principal es?",
            [
                "Quiero vender mi propiedad",
                "Quiero comprar en esta zona",
                "Inversión futura",
            ],
        )

    submit_lead = st.form_submit_button("Solicitar Evaluación Técnica Gratuita")

    if submit_lead:
        if nombre and (email or telefono):
            st.success(
                f"¡Gracias {nombre}! Haga clic en el botón de abajo para enviar sus datos directamente al equipo de Llave Dorada Inmobiliaria por WhatsApp."
            )

            # Reemplazar con el número de teléfono oficial de la inmobiliaria (ej: 593991234567)
            NUMERO_WHATSAPP = "593999633383"

            # Mensaje predeterminado formateado
            mensaje_wa = (
                f"🔑 *SOLICITUD DE EVALUACIÓN TÉCNICA - LLAVE DORADA INMOBILIARIA*\n\n"
                f"👤 *Cliente:* {nombre}\n"
                f"📱 *Teléfono:* {telefono if telefono else 'No especificado'}\n"
                f"📧 *Correo:* {email if email else 'No especificado'}\n"
                f"🎯 *Objetivo:* {interes}\n\n"
                f"📌 *DATOS DE LA PROPIEDAD CALCULADA:*\n"
                f"• Sector: {sector_seleccionado}\n"
                f"• Tipo: {tipo_inmueble}\n"
                f"• Valor Estimado Actual: ${valor_actual_total:,.2f}\n"
                f"• Valor Proyectado ({anios_proyeccion} años): ${valor_futuro_total:,.2f}"
            )

            # Codificar mensaje para URL
            mensaje_encoded = urllib.parse.quote(mensaje_wa)
            link_wa = (
                f"https://api.whatsapp.com/send?phone={NUMERO_WHATSAPP}&text={mensaje_encoded}"
            )

            # Botón visual de WhatsApp
            st.markdown(
                f"""
                <div style="text-align: center; margin-top: 15px;">
                    <a href="{link_wa}" target="_blank" class="btn-whatsapp">
                        📲 Abrir chat en WhatsApp y solicitar informe
                    </a>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.warning("Por favor ingrese su nombre y al menos un canal de contacto (Teléfono o Correo).")

# Footer Oficial de Marca
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #6B7280;'><i>En Llave Dorada Inmobiliaria cuidamos tu historia, pero también tu patrimonio 🔑✨</i></p>",
    unsafe_allow_html=True,
)