import random
import unicodedata
import urllib.parse

import pandas as pd
import requests
import streamlit as st


# =========================================================
# CONFIG
# =========================================================

st.set_page_config(
    page_title="Adamanta Groups",
    page_icon="🧗",
    layout="wide",
)
# =========================================================
# INTERFAZ MOBILE-FIRST
# =========================================================

st.markdown(
    """
    <style>

    :root {
        --adamanta-radius: 14px;
        --adamanta-touch: 48px;
    }

    .block-container {
        max-width: 1120px;
        padding-top: 1rem;
        padding-bottom: 6rem;
        padding-left: 1.25rem;
        padding-right: 1.25rem;
    }

    h1, h2, h3, h4,
    p, label,
    [data-testid="stMarkdownContainer"],
    [data-testid="stWidgetLabel"] {
        word-break: normal !important;
        overflow-wrap: break-word !important;
        hyphens: none !important;
    }

    h1 {
        font-size: clamp(1.8rem, 5vw, 2.6rem) !important;
        line-height: 1.12 !important;
    }

    h2 {
        font-size: clamp(1.35rem, 4vw, 1.9rem) !important;
        line-height: 1.18 !important;
    }

    h3 {
        font-size: clamp(1.12rem, 3.5vw, 1.45rem) !important;
        line-height: 1.22 !important;
    }

    [data-testid="stHeadingWithActionElements"],
    [data-testid="stHeadingWithActionElements"] h1,
    [data-testid="stHeadingWithActionElements"] h2,
    [data-testid="stHeadingWithActionElements"] h3 {
        overflow: visible !important;
        white-space: normal !important;
        text-overflow: unset !important;
    }

    .stButton > button,
    .stDownloadButton > button {
        width: 100%;
        min-height: var(--adamanta-touch);
        border-radius: var(--adamanta-radius);
        padding: .65rem .9rem;
        white-space: normal !important;
        line-height: 1.2 !important;
        font-weight: 650;
        touch-action: manipulation;
    }

    .stButton > button p,
    .stDownloadButton > button p {
        white-space: normal !important;
        word-break: normal !important;
        overflow-wrap: break-word !important;
        text-align: center;
        line-height: 1.15 !important;
    }

    div[data-baseweb="select"] > div,
    input,
    textarea {
        min-height: 2.9rem;
        font-size: 1rem !important;
        border-radius: 12px !important;
    }

    [data-testid="stNumberInput"] button {
        min-width: 2.8rem;
        min-height: 2.8rem;
    }

    [data-testid="stWidgetLabel"] p {
        white-space: normal !important;
        line-height: 1.2 !important;
    }

    div[data-testid="stMetric"] {
        width: 100%;
        min-width: 0;
        height: 100%;
        padding: .75rem .8rem;
        border: 1px solid rgba(128,128,128,.18);
        border-radius: var(--adamanta-radius);
    }

    div[data-testid="stMetricLabel"] p {
        white-space: normal !important;
        word-break: normal !important;
        overflow-wrap: break-word !important;
        line-height: 1.15 !important;
    }

    div[data-testid="stMetricValue"] {
        line-height: 1.05 !important;
        white-space: normal !important;
        overflow: visible !important;
    }

    [data-testid="stDataFrame"] {
        width: 100% !important;
        max-width: 100% !important;
        overflow: hidden;
        border-radius: var(--adamanta-radius);
    }

    [data-testid="stDataFrame"] > div,
    [data-testid="stDataFrame"] canvas {
        max-width: 100% !important;
    }

    div[data-testid="stExpander"] {
        border-radius: var(--adamanta-radius);
        overflow: hidden;
    }

    div[data-testid="stExpander"] summary {
        min-height: 3rem;
    }

    div[data-testid="stExpander"] summary p,
    [data-testid="stAlert"] p {
        white-space: normal !important;
        overflow-wrap: break-word !important;
        line-height: 1.2 !important;
    }

    [data-testid="stAlert"] {
        border-radius: var(--adamanta-radius);
    }

    .st-key-nav_planear,
    .st-key-nav_asistencia {
        position: sticky;
        bottom: .55rem;
        z-index: 999;
        padding: .55rem;
        margin-top: 1rem;
        border: 1px solid rgba(128,128,128,.20);
        border-radius: 16px;
        background: rgba(18,18,18,.90);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
    }

    @media (prefers-color-scheme: light) {
        .st-key-nav_planear,
        .st-key-nav_asistencia {
            background: rgba(255,255,255,.94);
        }
    }

    @media (max-width: 768px) {

        .block-container {
            padding-top: 4.75rem !important;
            padding-left: .85rem !important;
            padding-right: .85rem !important;
            padding-bottom: 6rem !important;
        }

        h1 {
            font-size: 1.72rem !important;
            line-height: 1.18 !important;
            margin-top: 0 !important;
            margin-bottom: .6rem !important;
            white-space: normal !important;
            overflow: visible !important;
        }

        h2 {
            font-size: 1.35rem !important;
            line-height: 1.22 !important;
        }

        h3 {
            font-size: 1.12rem !important;
            line-height: 1.25 !important;
        }

        p,
        label,
        [data-testid="stMarkdownContainer"] {
            font-size: .95rem;
            line-height: 1.35 !important;
        }

        div[data-testid="stHorizontalBlock"] {
            flex-wrap: wrap !important;
            gap: .55rem !important;
        }

        div[data-testid="stHorizontalBlock"]
        > div[data-testid="stColumn"] {
            flex: 1 1 calc(50% - .55rem) !important;
            min-width: 145px !important;
        }

        div[data-testid="stMetric"] {
            padding: .7rem .72rem;
            min-height: 5.2rem;
        }

        div[data-testid="stMetricLabel"] p {
            font-size: .76rem !important;
        }

        div[data-testid="stMetricValue"] {
            font-size: 1.28rem !important;
        }

        .stButton > button,
        .stDownloadButton > button {
            min-height: 3rem;
            font-size: .95rem;
            padding: .55rem .7rem;
        }

        [data-testid="stDataFrame"] {
            font-size: .82rem !important;
            border-radius: 12px;
        }
    }

    @media (max-width: 480px) {

        .block-container {
            padding-left: .7rem !important;
            padding-right: .7rem !important;
        }

        h1 {
            font-size: 1.58rem !important;
        }

        h2 {
            font-size: 1.28rem !important;
        }

        h3 {
            font-size: 1.08rem !important;
        }

        div[data-testid="stHorizontalBlock"]
        > div[data-testid="stColumn"] {
            flex: 1 1 100% !important;
            min-width: 100% !important;
        }

        .st-key-nav_planear
        div[data-testid="stHorizontalBlock"],
        .st-key-nav_asistencia
        div[data-testid="stHorizontalBlock"] {
            flex-wrap: nowrap !important;
        }

        .st-key-nav_planear
        div[data-testid="stHorizontalBlock"]
        > div[data-testid="stColumn"],
        .st-key-nav_asistencia
        div[data-testid="stHorizontalBlock"]
        > div[data-testid="stColumn"] {
            flex: 1 1 50% !important;
            min-width: 0 !important;
        }

        .st-key-nav_planear .stButton > button,
        .st-key-nav_asistencia .stButton > button {
            min-height: 3.1rem;
            padding: .45rem .35rem;
            font-size: .9rem;
        }

        div[data-testid="stMetric"] {
            min-height: auto;
            padding: .65rem .7rem;
        }

        div[data-testid="stMetricLabel"] p {
            font-size: .78rem !important;
        }

        div[data-testid="stMetricValue"] {
            font-size: 1.24rem !important;
        }

        [data-testid="stDataFrame"] {
            max-width: calc(100vw - 1.4rem) !important;
        }
    }

    </style>
    """,
    unsafe_allow_html=True,
)

SPREADSHEET_ID = "1liLy4wqzh5-dx6TCAN7XF62Jx7TYfusbPwftT0B9kjA"
SPREADSHEET_ID_FISICO = "1b08hMJJafom4jtrpF0yRxWMcohpR_AjhMpv9XCzmd4k"

HOJAS_EJERCICIOS = {
    1: "Lista de ejercicios Bloque 1",
    2: "Lista de ejercicios bloque 2",
    3: "Lista de ejercicios bloque 3",
    4: "Lista de ejercicios bloque 4",
}

HOJAS_CARGA = {
    1: "Carga de ejercicios Bloque 1",
    2: "Carga de ejercicios bloque 2",
    3: "Carga de ejercicios bloque 3",
    4: "Carga de ejercicios bloque 4",
}

HOJAS_FISICO = {
    "ejercicios": "Ejercicios",
    "reglas": "Reglas",
}

ZONAS_FISICO = [
    "Dedos",
    "Antebrazo / muñeca",
    "Tracción (espalda/bíceps)",
    "Empuje (pecho/tríceps)",
    "Hombro",
    "Core",
    "Piernas / cadera",
]


# =========================================================
# LOGIN
# =========================================================

if not st.user.is_logged_in:
    st.title("ADAMANTA GROUPS")
    st.subheader("Generador de sesiones y asistencia")
    st.write("Inicia sesión con Google para continuar.")

    if st.button(
        "Iniciar sesión con Google",
        type="primary",
        use_container_width=True,
    ):
        st.login()

    st.stop()

try:
    nombre_usuario = st.user.name
except Exception:
    nombre_usuario = "Usuario"


# =========================================================
# HELPERS GENERALES
# =========================================================

def limpiar_texto(valor):
    if pd.isna(valor):
        return ""
    return str(valor).strip()


def num(valor, default=0.0):
    valor = pd.to_numeric(valor, errors="coerce")
    return float(default) if pd.isna(valor) else float(valor)


def normalizar_nombre(texto):
    texto = limpiar_texto(texto).lower()
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(
        caracter
        for caracter in texto
        if not unicodedata.combining(caracter)
    )
    return " ".join(texto.split())


def obtener_bloque(semana):
    if 1 <= semana <= 13:
        return 1, "Proyección en piedra"
    if 14 <= semana <= 26:
        return 2, "Volumen, fuerza e hipertrofia"
    if 27 <= semana <= 39:
        return 3, "Técnica avanzada + transición a competencia"
    return 4, "Competencia + transición a roca"


def formatear_fecha_asistencia(valor):
    """Convierte fecha normal o serial de Google Sheets a DD/MM/YYYY."""
    if pd.isna(valor):
        return ""

    texto = str(valor).strip()
    numero = pd.to_numeric(texto, errors="coerce")

    if not pd.isna(numero) and 20000 <= float(numero) <= 80000:
        fecha = (
            pd.Timestamp("1899-12-30")
            + pd.to_timedelta(float(numero), unit="D")
        )
        return fecha.strftime("%d/%m/%Y")

    fecha = pd.to_datetime(texto, dayfirst=True, errors="coerce")
    if not pd.isna(fecha):
        return fecha.strftime("%d/%m/%Y")

    return texto


@st.cache_data(ttl=60)
def leer_hoja(nombre_hoja, spreadsheet_id=SPREADSHEET_ID, header=0):
    nombre_codificado = urllib.parse.quote(nombre_hoja)
    url = (
        "https://docs.google.com/spreadsheets/d/"
        f"{spreadsheet_id}/gviz/tq?"
        f"tqx=out:csv&sheet={nombre_codificado}"
    )

    df = pd.read_csv(url, header=header)

    if header is not None:
        df.columns = df.columns.astype(str).str.strip()

    return df


# =========================================================
# DESCRIPCIONES DE EJERCICIOS
# =========================================================

def obtener_descripciones_ejercicios(bloque, tipo_sesion):
    try:
        df_lista = leer_hoja(HOJAS_EJERCICIOS[int(bloque)])
    except Exception:
        return {}

    if df_lista.empty:
        return {}

    df_lista.columns = [limpiar_texto(columna) for columna in df_lista.columns]

    if "Tipo de sesión" not in df_lista.columns:
        return {}

    columnas_opciones = [
        columna
        for columna in [
            "Opción 1",
            "Opción 2",
            "Opción 3",
            "Opción 4",
            "Opción 5",
        ]
        if columna in df_lista.columns
    ]

    if not columnas_opciones:
        return {}

    tipo_buscado = limpiar_texto(tipo_sesion).lower()
    descripciones = {}

    for indice in range(len(df_lista)):
        tipo_actual = limpiar_texto(
            df_lista.iloc[indice].get("Tipo de sesión", "")
        )

        if tipo_actual.lower() != tipo_buscado:
            continue

        if indice + 1 >= len(df_lista):
            break

        fila_nombres = df_lista.iloc[indice]
        fila_descripciones = df_lista.iloc[indice + 1]

        for columna in columnas_opciones:
            nombre = limpiar_texto(fila_nombres.get(columna, ""))
            descripcion = limpiar_texto(
                fila_descripciones.get(columna, "")
            )

            if nombre:
                descripciones[nombre] = descripcion

        break

    return descripciones


# =========================================================
# GOOGLE SHEETS API
# =========================================================

def obtener_access_token():
    try:
        return st.user.tokens["access"]
    except Exception:
        st.error("No se encontró el token de Google.")
        st.info("Cierra sesión y vuelve a iniciar sesión.")
        st.stop()


def api_headers():
    return {
        "Authorization": f"Bearer {obtener_access_token()}",
        "Content-Type": "application/json",
    }


def _request_sheets(
    method,
    spreadsheet_id,
    rango,
    valores=None,
    append=False,
):
    rango_url = urllib.parse.quote(rango, safe="")

    if append:
        url = (
            "https://sheets.googleapis.com/v4/"
            f"spreadsheets/{spreadsheet_id}/"
            f"values/{rango_url}:append"
            "?valueInputOption=USER_ENTERED"
            "&insertDataOption=INSERT_ROWS"
        )
    else:
        url = (
            "https://sheets.googleapis.com/v4/"
            f"spreadsheets/{spreadsheet_id}/"
            f"values/{rango_url}"
        )
        if method in {"PUT", "POST"}:
            url += "?valueInputOption=USER_ENTERED"

    kwargs = {
        "headers": api_headers(),
        "timeout": 20,
    }

    if valores is not None:
        kwargs["json"] = {
            "range": rango,
            "majorDimension": "ROWS",
            "values": valores,
        }

    respuesta = requests.request(method, url, **kwargs)

    if respuesta.status_code == 401:
        st.error("La sesión de Google expiró.")
        st.stop()

    if respuesta.status_code == 403:
        st.error("Tu cuenta no tiene permiso para modificar esta hoja.")
        st.stop()

    respuesta.raise_for_status()
    return respuesta.json()


def sheets_get(rango):
    return _request_sheets(
        "GET",
        SPREADSHEET_ID,
        rango,
    ).get("values", [])


def sheets_update(rango, valores):
    return _request_sheets(
        "PUT",
        SPREADSHEET_ID,
        rango,
        valores,
    )


def sheets_append(rango, valores):
    return _request_sheets(
        "POST",
        SPREADSHEET_ID,
        rango,
        valores,
        append=True,
    )


# =========================================================
# ACONDICIONAMIENTO FÍSICO
# =========================================================

def obtener_reglas_fisico(df_reglas):
    factores = {}
    umbrales = {}

    for _, fila in df_reglas.iterrows():
        valores = [limpiar_texto(v) for v in fila.tolist()]

        for i, valor in enumerate(valores):
            valor = valor.lower()

            if valor == "antes" and i + 1 < len(fila):
                factor = pd.to_numeric(fila.iloc[i + 1], errors="coerce")
                if not pd.isna(factor):
                    factores["Antes"] = float(factor)

            if valor in ["después", "despues"] and i + 1 < len(fila):
                factor = pd.to_numeric(fila.iloc[i + 1], errors="coerce")
                if not pd.isna(factor):
                    factores["Después"] = float(factor)

        nombre = limpiar_texto(fila.iloc[0])

        if nombre in ZONAS_FISICO:
            media = pd.to_numeric(fila.iloc[1], errors="coerce")
            alta = pd.to_numeric(fila.iloc[2], errors="coerce")

            if not pd.isna(media) and not pd.isna(alta):
                umbrales[nombre] = {
                    "Media": float(media),
                    "Alta": float(alta),
                    "Recomendación MEDIA": limpiar_texto(fila.iloc[3]),
                    "Recomendación ALTA": limpiar_texto(fila.iloc[4]),
                }

    return factores, umbrales


def calcular_carga_fisica(
    ejercicios,
    momento,
    df_ejercicios,
    df_reglas,
):
    factores, umbrales = obtener_reglas_fisico(df_reglas)

    if momento == "Antes de escalar":
        factor = factores.get("Antes", 1.0)
    else:
        factor = factores.get("Después", 0.5)

    cargas = {zona: 0.0 for zona in ZONAS_FISICO}

    for ejercicio in ejercicios:
        nombre = ejercicio.get("Ejercicio", "")
        series = num(ejercicio.get("Series", 0))

        fila_df = df_ejercicios[
            df_ejercicios["Ejercicio"].astype(str).str.strip() == nombre
        ]

        if fila_df.empty:
            continue

        fila = fila_df.iloc[0]

        if limpiar_texto(fila.get("Tipo", "")).lower() == "activación":
            continue

        for zona in ZONAS_FISICO:
            calificacion = num(fila.get(zona, 0))
            cargas[zona] += calificacion * series * factor

    resultados = {}

    for zona in ZONAS_FISICO:
        carga = cargas[zona]
        regla = umbrales.get(zona)

        if not regla:
            resultados[zona] = {
                "Carga": carga,
                "Nivel": "SIN REGLA",
                "Recomendación": "",
            }
        elif carga >= regla["Alta"]:
            resultados[zona] = {
                "Carga": carga,
                "Nivel": "ALTA",
                "Recomendación": regla["Recomendación ALTA"],
            }
        elif carga >= regla["Media"]:
            resultados[zona] = {
                "Carga": carga,
                "Nivel": "MEDIA",
                "Recomendación": regla["Recomendación MEDIA"],
            }
        else:
            resultados[zona] = {
                "Carga": carga,
                "Nivel": "BAJA",
                "Recomendación": "Sin restricción específica.",
            }

    return {
        "Factor": float(factor),
        "Resultados": resultados,
    }


# =========================================================
# DEMANDA DE ESCALADA / COMPATIBILIDAD
# =========================================================

DEMANDA_ESCALADA = {
    "flash or trash": {
        "Dedos": 2,
        "Antebrazo / muñeca": 1,
        "Tracción (espalda/bíceps)": 2,
        "Empuje (pecho/tríceps)": 1,
        "Hombro": 2,
        "Core": 2,
        "Piernas / cadera": 2,
    },
    "simulación de competencia": {
        "Dedos": 3,
        "Antebrazo / muñeca": 2,
        "Tracción (espalda/bíceps)": 3,
        "Empuje (pecho/tríceps)": 2,
        "Hombro": 3,
        "Core": 3,
        "Piernas / cadera": 3,
    },
    "proyección": {
        "Dedos": 3,
        "Antebrazo / muñeca": 2,
        "Tracción (espalda/bíceps)": 3,
        "Empuje (pecho/tríceps)": 1,
        "Hombro": 2,
        "Core": 3,
        "Piernas / cadera": 2,
    },
    "corrección de técnica": {
        zona: 1 for zona in ZONAS_FISICO
    },
    "endurance técnico": {
        "Dedos": 2,
        "Antebrazo / muñeca": 3,
        "Tracción (espalda/bíceps)": 2,
        "Empuje (pecho/tríceps)": 1,
        "Hombro": 1,
        "Core": 2,
        "Piernas / cadera": 1,
    },
    "volumen/endurance técnico": {
        "Dedos": 2,
        "Antebrazo / muñeca": 3,
        "Tracción (espalda/bíceps)": 2,
        "Empuje (pecho/tríceps)": 1,
        "Hombro": 1,
        "Core": 2,
        "Piernas / cadera": 1,
    },
    "dinámicos": {
        "Dedos": 2,
        "Antebrazo / muñeca": 1,
        "Tracción (espalda/bíceps)": 2,
        "Empuje (pecho/tríceps)": 1,
        "Hombro": 3,
        "Core": 3,
        "Piernas / cadera": 3,
    },
    "coordinación": {
        "Dedos": 1,
        "Antebrazo / muñeca": 1,
        "Tracción (espalda/bíceps)": 1,
        "Empuje (pecho/tríceps)": 1,
        "Hombro": 2,
        "Core": 3,
        "Piernas / cadera": 3,
    },
    "habilidades técnicas": {
        "Dedos": 1,
        "Antebrazo / muñeca": 1,
        "Tracción (espalda/bíceps)": 1,
        "Empuje (pecho/tríceps)": 1,
        "Hombro": 1,
        "Core": 2,
        "Piernas / cadera": 2,
    },
    "movilidad aplicada": {
        "Dedos": 0,
        "Antebrazo / muñeca": 0,
        "Tracción (espalda/bíceps)": 0,
        "Empuje (pecho/tríceps)": 0,
        "Hombro": 1,
        "Core": 1,
        "Piernas / cadera": 1,
    },
}
def calcular_compatibilidad(
    tipo_sesion,
    carga_por_zona,
    momento,
):
    demanda = DEMANDA_ESCALADA.get(
        limpiar_texto(tipo_sesion).lower(),
        {zona: 1 for zona in ZONAS_FISICO},
    )

    mapa = {
        "BAJA": 0,
        "MEDIA": 1,
        "ALTA": 2,
    }

    total = 0.0
    coincidencias = []

    for zona in ZONAS_FISICO:
        demanda_zona = demanda.get(zona, 0)
        nivel = (
            carga_por_zona
            .get(zona, {})
            .get("Nivel", "BAJA")
        )
        intensidad = mapa.get(nivel, 0)
        puntaje = demanda_zona * intensidad

        if momento == "Antes de escalar":
            puntaje *= 1.25

        total += puntaje

        if demanda_zona >= 2 and nivel in ["MEDIA", "ALTA"]:
            coincidencias.append(
                {
                    "Zona": zona,
                    "Demanda escalada": demanda_zona,
                    "Carga física": nivel,
                    "Puntaje": round(puntaje, 1),
                }
            )

    if total >= 12:
        nivel = "ALTA INTERFERENCIA"
    elif total >= 6:
        nivel = "REVISAR"
    else:
        nivel = "COMPATIBLE"

    return {
        "Puntaje": round(total, 1),
        "Nivel": nivel,
        "Coincidencias": sorted(
            coincidencias,
            key=lambda x: x["Puntaje"],
            reverse=True,
        ),
        "Demanda escalada": demanda,
    }


# =========================================================
# GUARDAR ASISTENCIA
# =========================================================

def guardar_asistencia(
    fecha,
    semana,
    sesion,
    grupo,
    alumno,
    estado,
):
    fecha_normalizada = formatear_fecha_asistencia(fecha)

    valores = sheets_get("'Asistencia'!A:F")

    nueva_fila = [
        fecha_normalizada,
        int(semana),
        int(sesion),
        str(grupo).strip(),
        str(alumno).strip(),
        str(estado).strip(),
    ]

    fila_encontrada = None

    for numero_fila, fila in enumerate(valores[1:], start=2):
        if len(fila) < 5:
            continue

        fecha_existente = formatear_fecha_asistencia(fila[0])

        try:
            semana_existente = int(float(fila[1]))
            sesion_existente = int(float(fila[2]))
        except (ValueError, TypeError):
            continue

        grupo_existente = str(fila[3]).strip().lower()
        alumno_existente = str(fila[4]).strip().lower()

        if (
            fecha_existente == fecha_normalizada
            and semana_existente == int(semana)
            and sesion_existente == int(sesion)
            and grupo_existente == str(grupo).strip().lower()
            and alumno_existente == str(alumno).strip().lower()
        ):
            fila_encontrada = numero_fila
            break

    if fila_encontrada:
        sheets_update(
            f"'Asistencia'!A{fila_encontrada}:F{fila_encontrada}",
            [nueva_fila],
        )
        return "actualizado"

    sheets_append(
        "'Asistencia'!A:F",
        [nueva_fila],
    )
    return "creado"


# =========================================================
# CARGAR BASE FÍSICA
# =========================================================

try:
    df_ejercicios_fisico = leer_hoja(
        HOJAS_FISICO["ejercicios"],
        SPREADSHEET_ID_FISICO,
    )

    df_reglas_fisico = leer_hoja(
        HOJAS_FISICO["reglas"],
        SPREADSHEET_ID_FISICO,
        header=None,
    )

    BASE_FISICO_CONECTADA = True
    ERROR_BASE_FISICO = ""

except Exception as error:
    df_ejercicios_fisico = pd.DataFrame()
    df_reglas_fisico = pd.DataFrame()
    BASE_FISICO_CONECTADA = False
    ERROR_BASE_FISICO = str(error)


# =========================================================
# CARGAR DATOS PRINCIPALES
# =========================================================

try:
    df_distribucion = leer_hoja("Distribucion semanal")
    df_alumnos = leer_hoja("Alumnos")

    columnas_alumnos_requeridas = ["Alumno", "Grupo"]
    columnas_faltantes = [
        columna
        for columna in columnas_alumnos_requeridas
        if columna not in df_alumnos.columns
    ]

    if columnas_faltantes:
        st.error("La hoja 'Alumnos' no tiene la estructura necesaria.")
        st.write("Faltan estas columnas:")
        for columna in columnas_faltantes:
            st.write(f"• {columna}")
        st.stop()

    df_alumnos["Alumno"] = (
        df_alumnos["Alumno"]
        .astype(str)
        .str.strip()
    )

    df_alumnos["Grupo"] = (
        df_alumnos["Grupo"]
        .astype(str)
        .str.strip()
    )

    grupos_disponibles = (
        df_alumnos["Grupo"]
        .dropna()
        .astype(str)
        .str.strip()
    )

    grupos_disponibles = sorted(
        [
            grupo
            for grupo in grupos_disponibles.unique().tolist()
            if grupo
        ]
    )

    if not grupos_disponibles:
        st.error("No hay grupos registrados en la hoja 'Alumnos'.")
        st.stop()

    st.sidebar.markdown("### 👥 Grupo de trabajo")

    grupo_seleccionado = st.sidebar.selectbox(
        "Selecciona el grupo",
        grupos_disponibles,
        key="grupo_seleccionado_global",
    )

    grupo_anterior = st.session_state.get("_grupo_anterior")

    if (
        grupo_anterior is not None
        and grupo_anterior != grupo_seleccionado
    ):
        for clave in [
            "sesion_planificada",
            "vista_coach_resumen",
        ]:
            if clave in st.session_state:
                del st.session_state[clave]

    st.session_state["_grupo_anterior"] = grupo_seleccionado

    df_alumnos_grupo = (
        df_alumnos[
            df_alumnos["Grupo"] == grupo_seleccionado
        ]
        .copy()
    )

    if "Activo" in df_alumnos_grupo.columns:
        activos_validos = [
            "sí",
            "si",
            "activo",
            "true",
            "1",
            "yes",
        ]

        df_alumnos_grupo = (
            df_alumnos_grupo[
                df_alumnos_grupo["Activo"]
                .astype(str)
                .str.strip()
                .str.lower()
                .isin(activos_validos)
            ]
            .copy()
        )

    alumnos = (
        df_alumnos_grupo["Alumno"]
        .dropna()
        .astype(str)
        .str.strip()
        .tolist()
    )
    alumnos = [alumno for alumno in alumnos if alumno]

    conexion_ok = True

except Exception as error:
    conexion_ok = False
    st.error("No se pudo leer la base de datos.")
    st.code(str(error))


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("ADAMANTA")
st.sidebar.caption(f"👤 {nombre_usuario}")

if conexion_ok:
    st.sidebar.success("Base de datos conectada")
else:
    st.sidebar.error("Sin conexión")

pagina = st.sidebar.radio(
    "Navegación",
    [
        "Inicio",
        "Planear sesión",
        "Resumen de sesión",
        "Acondicionamiento físico",
        "Asistencia",
    ],
)

if st.sidebar.button(
    "Cerrar sesión",
    use_container_width=True,
):
    st.logout()

if not conexion_ok:
    st.stop()


# =========================================================
# DISTRIBUCIÓN SEMANAL
# =========================================================

df_distribucion["Semana"] = pd.to_numeric(
    df_distribucion["Semana"],
    errors="coerce",
)


# =========================================================
# INICIO
# =========================================================

if pagina == "Inicio":
    st.title("ADAMANTA GROUPS")
    st.subheader("Generador de sesiones y asistencia")
    st.caption("Planificación · Acondicionamiento físico · Asistencia")
    st.divider()

    total_alumnos = len(df_alumnos_grupo)
    sesiones_registradas = 0
    asistencia_promedio = 0.0
    ultima_asistencia = "-"
    ultima_fecha = "-"

    try:
        df_asistencia_inicio = leer_hoja("Asistencia")

        columnas_necesarias = [
            "Fecha",
            "Semana",
            "Sesión",
            "Grupo",
            "Alumno",
            "Estado",
        ]

        if all(
            columna in df_asistencia_inicio.columns
            for columna in columnas_necesarias
        ):
            df_asistencia_inicio["Grupo"] = (
                df_asistencia_inicio["Grupo"]
                .astype(str)
                .str.strip()
            )
            df_asistencia_inicio["Estado"] = (
                df_asistencia_inicio["Estado"]
                .astype(str)
                .str.strip()
            )

            df_asistencia_inicio = (
                df_asistencia_inicio[
                    df_asistencia_inicio["Grupo"]
                    .str.lower()
                    == str(grupo_seleccionado).strip().lower()
                ]
                .copy()
            )

            if not df_asistencia_inicio.empty:
                df_asistencia_inicio["Fecha"] = (
                    df_asistencia_inicio["Fecha"]
                    .apply(formatear_fecha_asistencia)
                )

                df_asistencia_inicio["Presente"] = (
                    df_asistencia_inicio["Estado"]
                    .str.lower()
                    .eq("presente")
                    .astype(int)
                )

                total_registros = len(df_asistencia_inicio)
                total_presentes = int(
                    df_asistencia_inicio["Presente"].sum()
                )

                asistencia_promedio = (
                    total_presentes / total_registros * 100
                    if total_registros
                    else 0
                )

                sesiones_unicas = (
                    df_asistencia_inicio[
                        ["Fecha", "Semana", "Sesión"]
                    ]
                    .drop_duplicates()
                )
                sesiones_registradas = len(sesiones_unicas)

                df_asistencia_inicio["Fecha_dt"] = pd.to_datetime(
                    df_asistencia_inicio["Fecha"],
                    dayfirst=True,
                    errors="coerce",
                )
                df_asistencia_inicio["Semana_num"] = pd.to_numeric(
                    df_asistencia_inicio["Semana"],
                    errors="coerce",
                )
                df_asistencia_inicio["Sesion_num"] = pd.to_numeric(
                    df_asistencia_inicio["Sesión"],
                    errors="coerce",
                )

                df_ordenado = df_asistencia_inicio.sort_values(
                    ["Fecha_dt", "Semana_num", "Sesion_num"]
                )
                ultima_fila = df_ordenado.iloc[-1]

                ultima_fecha = str(ultima_fila["Fecha"])
                ultima_semana = ultima_fila["Semana"]
                ultima_sesion = ultima_fila["Sesión"]

                registros_ultima = df_asistencia_inicio[
                    df_asistencia_inicio["Fecha"].astype(str).eq(
                        str(ultima_fecha)
                    )
                    & df_asistencia_inicio["Semana"].astype(str).eq(
                        str(ultima_semana)
                    )
                    & df_asistencia_inicio["Sesión"].astype(str).eq(
                        str(ultima_sesion)
                    )
                ]

                presentes_ultima = int(
                    registros_ultima["Presente"].sum()
                )
                total_ultima = len(registros_ultima)

                porcentaje_ultima = (
                    presentes_ultima / total_ultima * 100
                    if total_ultima
                    else 0
                )
                ultima_asistencia = f"{porcentaje_ultima:.1f}%"

    except Exception:
        pass

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Alumnos activos", total_alumnos)
    col2.metric("Sesiones registradas", sesiones_registradas)
    col3.metric("Asistencia promedio", f"{asistencia_promedio:.1f}%")
    col4.metric("Última asistencia", ultima_asistencia)

    st.divider()
    st.subheader(grupo_seleccionado)
    st.caption(f"Último registro de asistencia: {ultima_fecha}")

    st.dataframe(
        df_alumnos_grupo[["Alumno"]],
        use_container_width=True,
        hide_index=True,
    )

    plan_inicio = st.session_state.get("sesion_planificada")

    if (
        plan_inicio
        and plan_inicio.get("Grupo") == grupo_seleccionado
    ):
        st.divider()
        st.subheader("Sesión actual")

        col_s1, col_s2, col_s3 = st.columns(3)
        col_s1.metric("Semana", plan_inicio.get("Semana", "-"))
        col_s2.metric("Sesión", plan_inicio.get("Sesión", "-"))
        col_s3.metric("Tipo", plan_inicio.get("Tipo", "-"))


# =========================================================
# PLANEAR SESIÓN
# =========================================================

elif pagina == "Planear sesión":
    st.title("Planear sesión")
    st.caption("La programación se obtiene directamente de la base de datos.")

    col1, col2 = st.columns(2)

    with col1:
        semana = st.selectbox(
            "Semana",
            list(range(1, 53)),
            index=None,
            placeholder="Selecciona una semana...",
        )

    with col2:
        sesion = st.selectbox(
            "Sesión",
            [1, 2, 3, 4],
            index=None,
            placeholder="Selecciona una sesión...",
        )

    if semana is None or sesion is None:

        st.info(
            "Selecciona una semana y una sesión para comenzar."
        )

        st.stop()


    # =====================================================
    # BLOQUE
    # =====================================================

    bloque, nombre_bloque = obtener_bloque(
        semana
    )


    # =====================================================
    # SESIÓN PROGRAMADA
    # =====================================================

    fila_semana = (
        df_distribucion[
            df_distribucion[
                "Semana"
            ]
            ==
            semana
        ]
    )


    columna_sesion = (
        f"Sesión {sesion}"
    )


    if (
        fila_semana.empty
        or
        columna_sesion
        not in df_distribucion.columns
    ):

        st.error(
            "No se encontró la sesión programada."
        )

        st.stop()


    tipo_sesion = limpiar_texto(
        fila_semana
        .iloc[0][
            columna_sesion
        ]
    )


    st.info(
        f"Bloque {bloque} · "
        f"{nombre_bloque} · "
        f"Semana {semana} · "
        f"Sesión {sesion}"
    )


    st.metric(
        "Tipo de sesión",
        tipo_sesion
    )
    # =====================================================
    # LEER LISTA DE EJERCICIOS
    # =====================================================

    df_lista = leer_hoja(HOJAS_EJERCICIOS[bloque])
    primera_columna = df_lista.columns[0]

    coincidencia = df_lista[
        df_lista[primera_columna]
        .astype(str)
        .str.strip()
        .str.lower()
        == tipo_sesion.lower()
    ]

    ejercicios = []

    if not coincidencia.empty:
        indice = coincidencia.index[0]
        fila = df_lista.loc[indice]

        for columna in df_lista.columns[1:6]:
            nombre = limpiar_texto(fila[columna])
            if nombre and not nombre.lower().startswith("opción"):
                ejercicios.append(nombre)

    if not ejercicios:
        for i in range(len(df_lista)):
            valor = limpiar_texto(df_lista.iloc[i, 0])

            if valor.lower() == tipo_sesion.lower():
                if i + 1 < len(df_lista):
                    fila_siguiente = df_lista.iloc[i + 1]
                    for valor_ejercicio in fila_siguiente.iloc[1:6]:
                        ejercicio = limpiar_texto(valor_ejercicio)
                        if ejercicio:
                            ejercicios.append(ejercicio)
                break

    ejercicios = list(dict.fromkeys(ejercicios))

    if not ejercicios:
        st.error(f"No se encontraron ejercicios para {tipo_sesion}.")
        st.stop()

    st.divider()
    st.subheader("Ejercicios")

    cantidad = st.slider(
        "Cantidad de ejercicios",
        min_value=1,
        max_value=min(5, len(ejercicios)),
        value=min(3, len(ejercicios)),
    )

    modo = st.radio(
        "Modo de selección",
        ["Manual", "Aleatorio"],
        horizontal=True,
    )

    if modo == "Manual":
        seleccion = st.multiselect(
            "Selecciona los ejercicios",
            ejercicios,
            max_selections=cantidad,
        )
    else:
        clave = (
            f"aleatorio_{bloque}_{semana}_{sesion}_"
            f"{tipo_sesion}_{cantidad}"
        )

        if st.button(
            "Generar selección",
            use_container_width=True,
        ):
            st.session_state[clave] = random.sample(
                ejercicios,
                cantidad,
            )

        seleccion = st.session_state.get(clave, [])

        if seleccion:
            st.write("**Ejercicios seleccionados:**")
            for numero, ejercicio in enumerate(seleccion, start=1):
                st.write(f"{numero}. {ejercicio}")

    # =====================================================
    # PLAN DE CARGA
    # =====================================================

    if seleccion:
        st.divider()
        df_carga = leer_hoja(HOJAS_CARGA[bloque])

        columnas_requeridas_carga = [
            "Ejercicio",
            "Series/Boulders",
            "Movimientos",
            "Intentos",
            "RPE objetivo",
        ]

        columnas_faltantes_carga = [
            columna
            for columna in columnas_requeridas_carga
            if columna not in df_carga.columns
        ]

        if columnas_faltantes_carga:
            st.error("La hoja de carga no tiene la estructura nueva.")
            st.write("**Columnas faltantes:**")
            for columna in columnas_faltantes_carga:
                st.write(f"• {columna}")
            st.info(
                "La hoja debe contener: Ejercicio · Series/Boulders · "
                "Movimientos · Intentos · RPE objetivo."
            )
            st.stop()

        for columna in [
            "Series/Boulders",
            "Movimientos",
            "Intentos",
            "RPE objetivo",
        ]:
            df_carga[columna] = pd.to_numeric(
                df_carga[columna],
                errors="coerce",
            )

        df_carga["Ejercicio normalizado"] = (
            df_carga["Ejercicio"].apply(normalizar_nombre)
        )

        filas_plan = []
        ejercicios_sin_carga = []

        for ejercicio in seleccion:
            coincidencia_carga = df_carga[
                df_carga["Ejercicio normalizado"]
                == normalizar_nombre(ejercicio)
            ]

            if coincidencia_carga.empty:
                ejercicios_sin_carga.append(ejercicio)
                continue

            fila = coincidencia_carga.iloc[0]

            series_boulders = num(fila["Series/Boulders"])
            movimientos = num(fila["Movimientos"])
            intentos = num(fila["Intentos"])
            rpe_objetivo = num(fila["RPE objetivo"])

            volumen_ejercicio = movimientos * intentos
            carga_ejercicio = volumen_ejercicio * rpe_objetivo

            filas_plan.append(
                {
                    "Ejercicio": ejercicio,
                    "Series/Boulders": series_boulders,
                    "Movimientos": movimientos,
                    "Intentos": intentos,
                    "RPE objetivo": rpe_objetivo,
                    "Volumen": volumen_ejercicio,
                    "Carga": carga_ejercicio,
                }
            )

        if ejercicios_sin_carga:
            st.warning(
                "Algunos ejercicios seleccionados no tienen datos "
                "en la hoja de carga:"
            )
            for ejercicio in ejercicios_sin_carga:
                st.write(f"• {ejercicio}")

        df_plan = pd.DataFrame(filas_plan)

        if df_plan.empty:
            st.warning(
                "No se encontraron datos de carga para los ejercicios seleccionados."
            )
            st.stop()

        st.subheader("Plan de la sesión")

        df_plan_visual = df_plan.copy()
        for columna in [
            "Series/Boulders",
            "Movimientos",
            "Intentos",
            "Volumen",
            "Carga",
        ]:
            df_plan_visual[columna] = pd.to_numeric(
                df_plan_visual[columna],
                errors="coerce",
            ).round(0)

        df_plan_visual["RPE objetivo"] = pd.to_numeric(
            df_plan_visual["RPE objetivo"],
            errors="coerce",
        ).round(1)

        st.dataframe(
            df_plan_visual,
            use_container_width=True,
            hide_index=True,
        )

        volumen_total = pd.to_numeric(
            df_plan["Volumen"],
            errors="coerce",
        ).fillna(0).sum()

        carga_planificada = pd.to_numeric(
            df_plan["Carga"],
            errors="coerce",
        ).fillna(0).sum()

        intentos_planificados_total = pd.to_numeric(
            df_plan["Intentos"],
            errors="coerce",
        ).fillna(0).sum()

        rpe_medio = (
            carga_planificada / volumen_total
            if volumen_total > 0
            else 0
        )

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Intentos planificados", f"{intentos_planificados_total:.0f}")
        col2.metric("Volumen planificado", f"{volumen_total:.0f}")
        col3.metric("RPE objetivo", f"{rpe_medio:.1f}")
        col4.metric("Carga planificada", f"{carga_planificada:.0f}")

        st.caption(
            "Volumen = movimientos × intentos totales. "
            "La carga de cada ejercicio = volumen × RPE."
        )

        # =================================================
        # ACONDICIONAMIENTO FÍSICO DE LA SESIÓN
        # =================================================

        st.divider()
        st.subheader("Acondicionamiento físico")

        agregar_fisico = st.toggle(
            "Agregar acondicionamiento físico a esta sesión",
            value=False,
            key=f"agregar_fisico_{semana}_{sesion}",
        )

        acondicionamiento = {
            "Activo": False,
            "Tipo": None,
            "Momento": None,
            "Ejercicios": [],
        }

        if agregar_fisico:
            if not BASE_FISICO_CONECTADA:
                st.error(
                    "No se pudo conectar con la base de acondicionamiento físico."
                )
                st.stop()

            st.caption(
                "El acondicionamiento formará parte de esta misma sesión de escalada."
            )

            tipos_fisico = sorted(
                df_ejercicios_fisico["Tipo"]
                .dropna()
                .astype(str)
                .str.strip()
                .unique()
                .tolist()
            )

            tipo_fisico = st.selectbox(
                "Tipo de acondicionamiento",
                tipos_fisico,
                index=None,
                placeholder="Selecciona el tipo...",
                key=f"tipo_fisico_{semana}_{sesion}",
            )

            momento_fisico = st.radio(
                "Momento",
                [
                    "Antes de escalar",
                    "Después de escalar",
                ],
                horizontal=True,
                key=f"momento_fisico_{semana}_{sesion}",
            )

            if tipo_fisico is not None:
                df_tipo_fisico = (
                    df_ejercicios_fisico[
                        df_ejercicios_fisico["Tipo"]
                        .astype(str)
                        .str.strip()
                        == tipo_fisico
                    ]
                    .copy()
                )

                opciones_ejercicios = sorted(
                    df_tipo_fisico["Ejercicio"]
                    .dropna()
                    .astype(str)
                    .str.strip()
                    .unique()
                    .tolist()
                )

                numero_ejercicios_fisico = st.number_input(
                    "Número de ejercicios",
                    min_value=1,
                    max_value=10,
                    value=3,
                    step=1,
                    key=f"numero_fisico_{semana}_{sesion}",
                )

                ejercicios_fisicos = []
                ejercicios_utilizados = set()

                for i in range(int(numero_ejercicios_fisico)):
                    with st.expander(
                        f"Ejercicio {i + 1}",
                        expanded=True,
                    ):
                        ejercicio_fisico = st.selectbox(
                            "Ejercicio",
                            opciones_ejercicios,
                            index=None,
                            placeholder="Selecciona ejercicio...",
                            key=f"ejercicio_fisico_{semana}_{sesion}_{i}",
                        )

                        if ejercicio_fisico is None:
                            continue

                        if ejercicio_fisico in ejercicios_utilizados:
                            st.warning("Este ejercicio ya fue seleccionado.")
                            continue

                        ejercicios_utilizados.add(ejercicio_fisico)

                        fila_ejercicio = (
                            df_tipo_fisico[
                                df_tipo_fisico["Ejercicio"]
                                .astype(str)
                                .str.strip()
                                == ejercicio_fisico
                            ]
                            .iloc[0]
                        )

                        equipo = limpiar_texto(
                            fila_ejercicio.get("Equipo", "")
                        )
                        zona_principal = limpiar_texto(
                            fila_ejercicio.get("Zona principal", "")
                        )

                        col_info1, col_info2 = st.columns(2)
                        col_info1.caption(
                            f"Equipo: {equipo if equipo else '—'}"
                        )
                        col_info2.caption(
                            f"Zona principal: {zona_principal if zona_principal else '—'}"
                        )

                        col1_f, col2_f = st.columns(2)

                        series = col1_f.number_input(
                            "Series",
                            min_value=1,
                            max_value=20,
                            value=3,
                            step=1,
                            key=f"series_fisico_{semana}_{sesion}_{i}",
                        )

                        repeticiones = col2_f.number_input(
                            "Repeticiones",
                            min_value=1,
                            max_value=100,
                            value=8,
                            step=1,
                            key=f"reps_fisico_{semana}_{sesion}_{i}",
                        )

                        col3_f, col4_f = st.columns(2)

                        carga_externa = col3_f.number_input(
                            "Carga externa (kg)",
                            min_value=0.0,
                            value=0.0,
                            step=0.5,
                            key=f"carga_fisico_{semana}_{sesion}_{i}",
                        )

                        rpe_objetivo = col4_f.number_input(
                            "RPE objetivo",
                            min_value=1.0,
                            max_value=10.0,
                            value=7.0,
                            step=0.5,
                            key=f"rpe_fisico_{semana}_{sesion}_{i}",
                        )

                        ejercicios_fisicos.append(
                            {
                                "Ejercicio": ejercicio_fisico,
                                "Tipo": tipo_fisico,
                                "Equipo": equipo,
                                "Zona principal": zona_principal,
                                "Series": int(series),
                                "Repeticiones": int(repeticiones),
                                "Carga externa": float(carga_externa),
                                "RPE objetivo": float(rpe_objetivo),
                            }
                        )

                resultado_carga_fisica = calcular_carga_fisica(
                    ejercicios_fisicos,
                    momento_fisico,
                    df_ejercicios_fisico,
                    df_reglas_fisico,
                )

                carga_por_zona = resultado_carga_fisica["Resultados"]

                compatibilidad = calcular_compatibilidad(
                    tipo_sesion,
                    carga_por_zona,
                    momento_fisico,
                )

                acondicionamiento = {
                    "Activo": bool(ejercicios_fisicos),
                    "Tipo": tipo_fisico,
                    "Momento": momento_fisico,
                    "Factor momento": resultado_carga_fisica["Factor"],
                    "Ejercicios": ejercicios_fisicos,
                    "Carga por zona": carga_por_zona,
                    "Compatibilidad": compatibilidad,
                }

                if ejercicios_fisicos:
                    st.divider()
                    st.markdown("### Resumen del acondicionamiento")

                    col_f1, col_f2 = st.columns(2)
                    col_f1.write(f"**Tipo:** {tipo_fisico}")
                    col_f2.write(f"**Momento:** {momento_fisico}")
                    st.caption(
                        f"Factor aplicado: {resultado_carga_fisica['Factor']:.1f}"
                    )

                    for numero, ejercicio in enumerate(
                        ejercicios_fisicos,
                        start=1,
                    ):
                        st.write(
                            f"**{numero}. {ejercicio['Ejercicio']}** — "
                            f"{ejercicio['Series']} × {ejercicio['Repeticiones']} · "
                            f"{ejercicio['Carga externa']:.1f} kg · "
                            f"RPE {ejercicio['RPE objetivo']:.1f}"
                        )
                        
                        st.markdown(
                        "### Carga física por zona"
                    )


                    filas_carga = []


                    for zona, datos in carga_por_zona.items():

                        filas_carga.append(
                            {
                                "Zona": zona,
                                "Carga": round(
                                    datos["Carga"],
                                    1
                                ),
                                "Nivel": datos["Nivel"],
                            }
                        )


                    df_carga_fisica_visual = pd.DataFrame(
                        filas_carga
                    )


                    st.dataframe(
                        df_carga_fisica_visual,
                        use_container_width=True,
                        hide_index=True
                    )


                    niveles_altos = sum(
                        1
                        for datos in carga_por_zona.values()
                        if datos["Nivel"] == "ALTA"
                    )


                    niveles_medios = sum(
                        1
                        for datos in carga_por_zona.values()
                        if datos["Nivel"] == "MEDIA"
                    )


                    niveles_bajos = sum(
                        1
                        for datos in carga_por_zona.values()
                        if datos["Nivel"] == "BAJA"
                    )


                    col_n1, col_n2, col_n3 = st.columns(
                        3
                    )


                    col_n1.metric(
                        "Zonas ALTA",
                        niveles_altos
                    )


                    col_n2.metric(
                        "Zonas MEDIA",
                        niveles_medios
                    )


                    col_n3.metric(
                        "Zonas BAJA",
                        niveles_bajos
                    )


                    st.markdown(
                        "### Recomendaciones para la escalada"
                    )
                    hay_alertas = False

                    for zona, datos in carga_por_zona.items():
                        nivel = datos["Nivel"]
                        recomendacion = datos["Recomendación"]

                        if nivel == "ALTA":
                            hay_alertas = True
                            st.error(
                                f"🔴 **{zona} · ALTA**\n\n{recomendacion}"
                            )
                        elif nivel == "MEDIA":
                            hay_alertas = True
                            st.warning(
                                f"🟠 **{zona} · MEDIA**\n\n{recomendacion}"
                            )

                    if not hay_alertas:
                        st.success(
                            "✅ Todas las zonas están en carga BAJA. "
                            "No hay restricciones específicas para la sesión de escalada."
                        )

                    st.divider()
                    st.markdown("### Compatibilidad escalada + físico")

                    nivel_compatibilidad = compatibilidad["Nivel"]
                    puntaje_compatibilidad = compatibilidad["Puntaje"]
                    coincidencias_compatibilidad = compatibilidad["Coincidencias"]

                    if nivel_compatibilidad == "COMPATIBLE":
                        st.success(
                            "✅ **COMPATIBLE**\n\n"
                            "La carga del acondicionamiento físico presenta poca "
                            "interferencia con las zonas más demandadas por esta sesión."
                        )
                    elif nivel_compatibilidad == "REVISAR":
                        st.warning(
                            "🟠 **REVISAR**\n\n"
                            "Existe coincidencia entre algunas zonas cargadas en el "
                            "acondicionamiento y las demandas de la sesión."
                        )
                    else:
                        st.error(
                            "🔴 **ALTA INTERFERENCIA**\n\n"
                            "El acondicionamiento físico carga varias de las mismas "
                            "zonas que serán muy demandadas durante la sesión."
                        )

                    st.metric(
                        "Puntaje de interferencia",
                        f"{puntaje_compatibilidad:.1f}",
                    )
                    st.caption(
                        "Menor puntaje = mayor compatibilidad."
                    )

                    if coincidencias_compatibilidad:
                        st.markdown("#### Zonas a considerar")
                        mapa_demanda_texto = {
                            0: "Nula",
                            1: "Baja",
                            2: "Media",
                            3: "Alta",
                        }

                        filas_compatibilidad = []
                        for item in coincidencias_compatibilidad:
                            filas_compatibilidad.append(
                                {
                                    "Zona": item["Zona"],
                                    "Demanda escalada": mapa_demanda_texto.get(
                                        item["Demanda escalada"],
                                        str(item["Demanda escalada"]),
                                    ),
                                    "Carga física": item["Carga física"],
                                    "Interferencia": item["Puntaje"],
                                }
                            )

                        st.dataframe(
                            pd.DataFrame(filas_compatibilidad),
                            use_container_width=True,
                            hide_index=True,
                        )
                    else:
                        st.info(
                            "No se detectaron coincidencias relevantes entre la carga "
                            "física y las zonas más demandadas por esta sesión."
                        )

                    st.markdown("#### Lectura para el coach")

                    if nivel_compatibilidad == "COMPATIBLE":
                        st.write("La combinación puede mantenerse como está planificada.")
                    elif nivel_compatibilidad == "REVISAR":
                        if momento_fisico == "Antes de escalar":
                            st.write(
                                "Conviene revisar el volumen o la intensidad del "
                                "acondicionamiento antes de escalar."
                            )
                        else:
                            st.write(
                                "La combinación es exigente, pero al realizar el físico "
                                "después de escalar se reduce su interferencia con el rendimiento principal."
                            )
                    else:
                        if momento_fisico == "Antes de escalar":
                            st.write(
                                "Considera mover el acondicionamiento físico después de "
                                "escalar o reducir la carga de las zonas con mayor coincidencia."
                            )
                        else:
                            st.write(
                                "La carga combinada de la sesión es alta. Conviene revisar "
                                "las zonas señaladas antes de añadir más volumen físico."
                            )

        # =================================================
        # GUARDAR SESIÓN EN SESSION STATE
        # =================================================

        if (
            len(seleccion) == cantidad
            and len(df_plan) == cantidad
        ):
            ejercicios_detalle = df_plan.to_dict(orient="records")

            st.session_state["sesion_planificada"] = {
                "Grupo": grupo_seleccionado,
                "Semana": int(semana),
                "Sesión": int(sesion),
                "Bloque": int(bloque),
                "Tipo": tipo_sesion,
                "Ejercicios": seleccion,
                "Ejercicios detalle": ejercicios_detalle,
                "Intentos": int(round(intentos_planificados_total)),
                "Volumen": float(volumen_total),
                "RPE": float(rpe_medio),
                "Carga": float(carga_planificada),
                "Acondicionamiento": acondicionamiento,
            }

            st.success("✅ Sesión generada correctamente.")
            st.caption(
                f"{len(ejercicios_detalle)} ejercicios · "
                f"{int(round(intentos_planificados_total))} intentos · "
                f"{volumen_total:.0f} movimientos estimados · "
                f"carga {carga_planificada:.0f}"
            )
        else:
            st.info(
                f"Selecciona exactamente {cantidad} ejercicio(s) con datos de carga "
                "para generar la sesión."
            )


# =========================================================
# RESUMEN DE SESIÓN
# =========================================================

elif pagina == "Resumen de sesión":
    st.title("📋 Resumen de sesión")

    plan = st.session_state.get("sesion_planificada")

    if not plan:
        st.warning("Primero debes planear una sesión.")
        st.info(
            "Ve a 'Planear sesión', selecciona los ejercicios y genera la planeación."
        )
        st.stop()

    if plan.get("Grupo") != grupo_seleccionado:
        st.warning(
            f"La sesión pertenece a {plan.get('Grupo')}. "
            f"Actualmente estás trabajando con {grupo_seleccionado}."
        )
        st.stop()

    vista_coach = st.toggle(
        "👁️ Vista coach",
        value=False,
        key="vista_coach_resumen",
    )

    st.subheader("Información general")

    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("Grupo", plan.get("Grupo", "-"))
    col2.metric("Semana", plan.get("Semana", "-"))
    col3.metric("Sesión", plan.get("Sesión", "-"))
    col4.metric("Bloque", plan.get("Bloque", "-"))
    col5.metric("Tipo", plan.get("Tipo", "-"))

    st.divider()

    ejercicios_detalle = plan.get("Ejercicios detalle", [])
    descripciones_ejercicios = obtener_descripciones_ejercicios(
        bloque=plan.get("Bloque", 1),
        tipo_sesion=plan.get("Tipo", ""),
    )

    if isinstance(ejercicios_detalle, pd.DataFrame):
        df_resumen_escalada = ejercicios_detalle.copy()
    else:
        df_resumen_escalada = pd.DataFrame(ejercicios_detalle)

    if not df_resumen_escalada.empty:
        df_resumen_escalada["Descripción"] = (
            df_resumen_escalada["Ejercicio"]
            .apply(
                lambda ejercicio: descripciones_ejercicios.get(
                    limpiar_texto(ejercicio),
                    "",
                )
            )
        )

    st.subheader("🧗 Escalada")

    if vista_coach:
        if df_resumen_escalada.empty:
            st.info("No hay ejercicios de escalada guardados.")
        else:
            for indice, fila in (
                df_resumen_escalada
                .reset_index(drop=True)
                .iterrows()
            ):
                ejercicio = fila.get(
                    "Ejercicio",
                    f"Ejercicio {indice + 1}",
                )

                st.markdown(f"### {indice + 1}. {ejercicio}")

                descripcion = fila.get("Descripción", "")
                if pd.notna(descripcion) and limpiar_texto(descripcion):
                    st.info(limpiar_texto(descripcion))

                c1, c2, c3, c4 = st.columns(4)
                series = fila.get("Series/Boulders", 0)
                movimientos = fila.get("Movimientos", 0)
                intentos = fila.get("Intentos", 0)
                rpe = fila.get("RPE objetivo", 0)

                c1.metric("Series / Boulders", f"{num(series):g}")
                c2.metric("Movimientos", f"{num(movimientos):g}")
                c3.metric("Intentos", f"{num(intentos):g}")
                c4.metric("RPE", f"{num(rpe):g}")
                st.divider()
    else:
        if df_resumen_escalada.empty:
            st.info("No hay ejercicios de escalada guardados en esta sesión.")
        else:
            for _, fila in df_resumen_escalada.iterrows():
                col1, col2 = st.columns([1, 3])
                with col1:
                    st.markdown(f"**{fila.get('Ejercicio', '')}**")
                with col2:
                    st.write(fila.get("Descripción", ""))
                st.divider()

    st.markdown("### Carga planificada")

    intentos_plan = plan.get("Intentos", 0)
    volumen_plan = plan.get("Volumen", 0)
    rpe_plan = plan.get("RPE", 0)
    carga_plan = plan.get("Carga", 0)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Intentos", int(round(intentos_plan)))
    c2.metric("Volumen", int(round(volumen_plan)))
    c3.metric("RPE objetivo", f"{float(rpe_plan):.1f}")
    c4.metric("Carga", int(round(carga_plan)))

    st.caption(
        "Volumen = movimientos × intentos totales. Carga = volumen × RPE."
    )

    st.divider()
    st.subheader("🏋️ Acondicionamiento físico")

    acondicionamiento = plan.get("Acondicionamiento", {})

    if (
        not acondicionamiento
        or not acondicionamiento.get("Activo", False)
    ):
        st.info("Esta sesión no tiene acondicionamiento físico planeado.")
    else:
        momento = acondicionamiento.get("Momento", "-")
        tipo_fisico = acondicionamiento.get("Tipo", "-")

        col_f1, col_f2 = st.columns(2)
        col_f1.write(f"**Tipo:** {tipo_fisico}")
        col_f2.write(f"**Momento:** {momento}")

        ejercicios_fisico = acondicionamiento.get("Ejercicios", [])

        if isinstance(ejercicios_fisico, pd.DataFrame):
            df_fisico_resumen = ejercicios_fisico.copy()
        elif isinstance(ejercicios_fisico, list):
            df_fisico_resumen = pd.DataFrame(ejercicios_fisico)
        else:
            df_fisico_resumen = pd.DataFrame()

        if not df_fisico_resumen.empty:
            if vista_coach:
                for indice, fila in (
                    df_fisico_resumen
                    .reset_index(drop=True)
                    .iterrows()
                ):
                    nombre = fila.get(
                        "Ejercicio",
                        f"Ejercicio {indice + 1}",
                    )
                    st.markdown(f"**{indice + 1}. {nombre}**")
                    st.caption(
                        f"Series: {fila.get('Series', '-')} | "
                        f"Repeticiones: {fila.get('Repeticiones', '-')} | "
                        f"Carga: {fila.get('Carga externa', 0)} kg | "
                        f"RPE: {fila.get('RPE objetivo', '-')}"
                    )
            else:
                st.dataframe(
                    df_fisico_resumen,
                    use_container_width=True,
                    hide_index=True,
                )
        else:
            st.info("No hay ejercicios físicos guardados en la planeación.")

        compatibilidad = acondicionamiento.get("Compatibilidad")

        if compatibilidad:
            st.markdown("### Compatibilidad")
            estado = compatibilidad.get("Nivel", "")
            puntuacion = compatibilidad.get("Puntaje")
            estado_mayusculas = str(estado).upper()

            if "ALTA" in estado_mayusculas or "INTERFERENCIA" in estado_mayusculas:
                st.error(f"🔴 {estado}")
            elif "REVISAR" in estado_mayusculas:
                st.warning(f"🟡 {estado}")
            else:
                st.success(f"🟢 {estado}")

            if puntuacion is not None:
                st.caption(
                    f"Puntuación de interferencia: {puntuacion}"
                )

        carga_zonas = acondicionamiento.get("Carga por zona")

        if carga_zonas and isinstance(carga_zonas, dict):
            st.markdown("### Carga física por zonas")
            filas_zonas = []

            for zona, datos in carga_zonas.items():
                if isinstance(datos, dict):
                    filas_zonas.append(
                        {
                            "Zona": zona,
                            "Carga": round(float(datos.get("Carga", 0)), 1),
                            "Nivel": datos.get("Nivel", ""),
                            "Recomendación": datos.get("Recomendación", ""),
                        }
                    )
                else:
                    filas_zonas.append(
                        {
                            "Zona": zona,
                            "Carga": datos,
                            "Nivel": "",
                            "Recomendación": "",
                        }
                    )

            st.dataframe(
                pd.DataFrame(filas_zonas),
                use_container_width=True,
                hide_index=True,
            )

    st.divider()
    st.subheader("📝 Orden de la sesión")

    if (
        acondicionamiento
        and acondicionamiento.get("Activo", False)
    ):
        momento_texto = str(
            acondicionamiento.get("Momento", "")
        ).lower()

        if "antes" in momento_texto:
            st.markdown(
                """
                **1. 🏋️ Acondicionamiento físico**  
                **2. 🧗 Escalada**
                """
            )
        else:
            st.markdown(
                """
                **1. 🧗 Escalada**  
                **2. 🏋️ Acondicionamiento físico**
                """
            )
    else:
        st.markdown("**1. 🧗 Escalada**")

    if vista_coach:
        st.divider()
        st.subheader("🎯 Resumen rápido del coach")
        st.markdown(
            f"""
            **Grupo:** {plan.get("Grupo", "-")}  
            **Semana:** {plan.get("Semana", "-")}  
            **Sesión:** {plan.get("Sesión", "-")}  
            **Bloque:** {plan.get("Bloque", "-")}  
            **Tipo:** {plan.get("Tipo", "-")}  
            **Intentos planificados:** {int(round(intentos_plan))}  
            **Volumen planificado:** {int(round(volumen_plan))}  
            **RPE objetivo:** {float(rpe_plan):.1f}  
            **Carga planificada:** {int(round(carga_plan))}
            """
        )


# =========================================================
# ACONDICIONAMIENTO FÍSICO
# =========================================================

elif pagina == "Acondicionamiento físico":
    st.title("Acondicionamiento físico")

    if not BASE_FISICO_CONECTADA:
        st.error("No se pudo conectar con la base de acondicionamiento físico.")
        st.code(ERROR_BASE_FISICO)
        st.stop()

    st.success("✅ Base de acondicionamiento físico conectada")

    total_ejercicios = len(df_ejercicios_fisico)
    tipos_ejercicio = (
        df_ejercicios_fisico["Tipo"]
        .dropna()
        .nunique()
    )
    zonas_principales = (
        df_ejercicios_fisico["Zona principal"]
        .dropna()
        .nunique()
    )

    col1, col2, col3 = st.columns(3)
    col1.metric("Ejercicios", total_ejercicios)
    col2.metric("Tipos", tipos_ejercicio)
    col3.metric("Zonas principales", zonas_principales)

    st.divider()
    st.subheader("Base de ejercicios")

    tipos_disponibles = sorted(
        df_ejercicios_fisico["Tipo"]
        .dropna()
        .astype(str)
        .str.strip()
        .unique()
        .tolist()
    )

    tipo_seleccionado = st.selectbox(
        "Tipo de ejercicio",
        tipos_disponibles,
        index=None,
        placeholder="Todos los tipos",
    )

    if tipo_seleccionado is None:
        ejercicios_mostrar = df_ejercicios_fisico.copy()
    else:
        ejercicios_mostrar = (
            df_ejercicios_fisico[
                df_ejercicios_fisico["Tipo"] == tipo_seleccionado
            ]
            .copy()
        )

    buscar_ejercicio = st.text_input(
        "Buscar ejercicio",
        placeholder="Ej. dominadas, press, core...",
    )

    if buscar_ejercicio:
        ejercicios_mostrar = ejercicios_mostrar[
            ejercicios_mostrar["Ejercicio"]
            .astype(str)
            .str.contains(
                                buscar_ejercicio,
                case=False,
                na=False,
            )
        ]

    columnas_mostrar = [
        "ID",
        "Ejercicio",
        "Tipo",
        "Equipo",
        "Zona principal",
        "Dedos",
        "Antebrazo / muñeca",
        "Tracción (espalda/bíceps)",
        "Empuje (pecho/tríceps)",
        "Hombro",
        "Core",
        "Piernas / cadera",
    ]

    columnas_disponibles = [
        columna
        for columna in columnas_mostrar
        if columna in ejercicios_mostrar.columns
    ]

    st.dataframe(
        ejercicios_mostrar[columnas_disponibles],
        use_container_width=True,
        hide_index=True,
    )

    st.caption(
        f"Mostrando {len(ejercicios_mostrar)} de {total_ejercicios} ejercicios."
    )


# =========================================================
# ASISTENCIA
# =========================================================

elif pagina == "Asistencia":

    st.title("Asistencia")

    pasos_asistencia = [
        "Datos",
        "Presentes",
        "Confirmar",
        "Historial",
    ]

    if "asistencia_paso" not in st.session_state:
        st.session_state["asistencia_paso"] = 1

    paso_asistencia = int(
        st.session_state.get(
            "asistencia_paso",
            1
        )
    )

    paso_asistencia = max(
        1,
        min(
            len(pasos_asistencia),
            paso_asistencia
        )
    )

    st.caption(
        f"Paso {paso_asistencia} de {len(pasos_asistencia)} · "
        f"{pasos_asistencia[paso_asistencia - 1]}"
    )

    st.progress(
        paso_asistencia / len(pasos_asistencia)
    )


    alumnos_asistencia = (
        df_alumnos_grupo["Alumno"]
        .dropna()
        .astype(str)
        .str.strip()
        .tolist()
    )

    alumnos_asistencia = [
        alumno
        for alumno in alumnos_asistencia
        if alumno
    ]


    if not alumnos_asistencia:

        st.warning(
            f"No hay alumnos activos en "
            f"{grupo_seleccionado}."
        )

        st.stop()


    # =====================================================
    # PASO 1 · DATOS
    # =====================================================

    if paso_asistencia == 1:

        st.subheader(
            "1. Datos de la sesión"
        )


        fecha_default = (
            st.session_state.get(
                "asistencia_fecha"
            )
        )


        fecha_asistencia = st.date_input(
            "Fecha",
            value=(
                fecha_default
                if fecha_default is not None
                else "today"
            ),
            key="_asistencia_fecha_widget",
        )


        semana_default = (
            st.session_state.get(
                "asistencia_semana",
                int(
                    fecha_asistencia
                    .isocalendar()
                    .week
                ),
            )
        )


        semana_asistencia = st.number_input(
            "Semana",
            min_value=1,
            max_value=53,
            value=int(
                semana_default
            ),
            step=1,
            key="_asistencia_semana_widget",
        )


        sesion_default = (
            st.session_state.get(
                "asistencia_sesion",
                1,
            )
        )


        sesion_asistencia = st.number_input(
            "Sesión",
            min_value=1,
            max_value=4,
            value=int(
                sesion_default
            ),
            step=1,
            key="_asistencia_sesion_widget",
        )


        st.info(
            f"{grupo_seleccionado} · "
            f"{len(alumnos_asistencia)} "
            f"alumnos activos"
        )


        with st.container(
            key="nav_asistencia"
        ):

            if st.button(
                "Siguiente →",
                type="primary",
                use_container_width=True,
                key="asistencia_next_1",
            ):

                cambio_datos = (
                    st.session_state.get(
                        "asistencia_fecha"
                    )
                    !=
                    fecha_asistencia

                    or

                    st.session_state.get(
                        "asistencia_semana"
                    )
                    !=
                    int(
                        semana_asistencia
                    )

                    or

                    st.session_state.get(
                        "asistencia_sesion"
                    )
                    !=
                    int(
                        sesion_asistencia
                    )
                )


                st.session_state[
                    "asistencia_fecha"
                ] = fecha_asistencia


                st.session_state[
                    "asistencia_semana"
                ] = int(
                    semana_asistencia
                )


                st.session_state[
                    "asistencia_sesion"
                ] = int(
                    sesion_asistencia
                )


                if cambio_datos:

                    st.session_state[
                        "asistencia_presentes"
                    ] = list(
                        alumnos_asistencia
                    )


                st.session_state[
                    "asistencia_paso"
                ] = 2


                st.rerun()


    # =====================================================
    # PASO 2 · PRESENTES
    # =====================================================

    elif paso_asistencia == 2:

        fecha_asistencia = (
            st.session_state.get(
                "asistencia_fecha"
            )
        )


        semana_asistencia = (
            st.session_state.get(
                "asistencia_semana"
            )
        )


        sesion_asistencia = (
            st.session_state.get(
                "asistencia_sesion"
            )
        )


        if (
            fecha_asistencia is None
            or
            semana_asistencia is None
            or
            sesion_asistencia is None
        ):

            st.session_state[
                "asistencia_paso"
            ] = 1

            st.rerun()


        st.subheader(
            "2. Alumnos presentes"
        )


        st.info(
            f"{fecha_asistencia.strftime('%d/%m/%Y')} · "
            f"Semana {semana_asistencia} · "
            f"Sesión {sesion_asistencia}"
        )


        presentes_guardados = [
            alumno
            for alumno in
            st.session_state.get(
                "asistencia_presentes",
                alumnos_asistencia,
            )
            if alumno in alumnos_asistencia
        ]


        presentes = st.multiselect(
            "Presentes",
            alumnos_asistencia,
            default=presentes_guardados,
            key="_asistencia_presentes_widget",
        )


        presentes_set = set(
            presentes
        )


        ausentes = [
            alumno
            for alumno in alumnos_asistencia
            if alumno not in presentes_set
        ]


        total_alumnos = len(
            alumnos_asistencia
        )


        total_presentes = len(
            presentes
        )


        total_ausentes = len(
            ausentes
        )


        porcentaje_sesion = (
            total_presentes
            /
            total_alumnos
            *
            100
            if total_alumnos > 0
            else 0
        )


        col_r1, col_r2 = st.columns(
            2
        )


        col_r1.metric(
            "Presentes",
            total_presentes
        )


        col_r2.metric(
            "Ausentes",
            total_ausentes
        )


        col_r3, col_r4 = st.columns(
            2
        )


        col_r3.metric(
            "Alumnos",
            total_alumnos
        )


        col_r4.metric(
            "Asistencia",
            f"{porcentaje_sesion:.1f}%"
        )


        if ausentes:

            with st.expander(
                "Ver ausentes",
                expanded=False,
            ):

                for alumno in ausentes:

                    st.write(
                        f"• {alumno}"
                    )


        else:

            st.success(
                "✅ Asistencia completa."
            )


        with st.container(
            key="nav_asistencia"
        ):

            col_back, col_next = (
                st.columns(
                    2
                )
            )


            if col_back.button(
                "← Atrás",
                use_container_width=True,
                key="asistencia_back_2",
            ):

                st.session_state[
                    "asistencia_paso"
                ] = 1

                st.rerun()


            if col_next.button(
                "Siguiente →",
                type="primary",
                use_container_width=True,
                key="asistencia_next_2",
            ):

                st.session_state[
                    "asistencia_presentes"
                ] = list(
                    presentes
                )


                st.session_state[
                    "asistencia_paso"
                ] = 3


                st.rerun()


    # =====================================================
    # PASO 3 · CONFIRMAR
    # =====================================================

    elif paso_asistencia == 3:

        fecha_asistencia = (
            st.session_state.get(
                "asistencia_fecha"
            )
        )


        semana_asistencia = (
            st.session_state.get(
                "asistencia_semana"
            )
        )


        sesion_asistencia = (
            st.session_state.get(
                "asistencia_sesion"
            )
        )


        presentes = (
            st.session_state.get(
                "asistencia_presentes",
                [],
            )
        )


        if (
            fecha_asistencia is None
            or
            semana_asistencia is None
            or
            sesion_asistencia is None
        ):

            st.session_state[
                "asistencia_paso"
            ] = 1

            st.rerun()


        presentes_set = set(
            presentes
        )


        ausentes = [
            alumno
            for alumno in alumnos_asistencia
            if alumno not in presentes_set
        ]


        total_alumnos = len(
            alumnos_asistencia
        )


        total_presentes = len(
            presentes
        )


        total_ausentes = len(
            ausentes
        )


        porcentaje_sesion = (
            total_presentes
            /
            total_alumnos
            *
            100
            if total_alumnos > 0
            else 0
        )


        st.subheader(
            "3. Confirmar asistencia"
        )


        st.info(
            f"{fecha_asistencia.strftime('%d/%m/%Y')} · "
            f"Semana {semana_asistencia} · "
            f"Sesión {sesion_asistencia} · "
            f"{grupo_seleccionado}"
        )


        col_c1, col_c2 = st.columns(
            2
        )


        col_c1.metric(
            "Presentes",
            total_presentes
        )


        col_c2.metric(
            "Ausentes",
            total_ausentes
        )


        st.metric(
            "Asistencia de la sesión",
            f"{porcentaje_sesion:.1f}%"
        )


        with st.expander(
            "Ver lista completa",
            expanded=False,
        ):

            tabla_confirmacion = (
                pd.DataFrame(
                    {
                        "Alumno":
                            alumnos_asistencia,

                        "Estado":
                            [
                                "Presente"
                                if alumno
                                in presentes_set
                                else "Ausente"
                                for alumno
                                in alumnos_asistencia
                            ],
                    }
                )
            )


            st.dataframe(
                tabla_confirmacion,
                use_container_width=True,
                hide_index=True,
            )


        with st.container(
            key="nav_asistencia"
        ):

            col_back, col_save = (
                st.columns(
                    2
                )
            )


            if col_back.button(
                "← Atrás",
                use_container_width=True,
                key="asistencia_back_3",
            ):

                st.session_state[
                    "asistencia_paso"
                ] = 2

                st.rerun()


            if col_save.button(
                "💾 Guardar",
                type="primary",
                use_container_width=True,
                key="asistencia_guardar",
            ):

                creados = 0
                actualizados = 0
                errores = []


                fecha_texto = (
                    fecha_asistencia.strftime(
                        "%d/%m/%Y"
                    )
                )


                with st.spinner(
                    "Guardando asistencia..."
                ):

                    for alumno in (
                        alumnos_asistencia
                    ):

                        estado = (
                            "Presente"
                            if alumno
                            in presentes_set
                            else "Ausente"
                        )


                        try:

                            resultado = (
                                guardar_asistencia(
                                    fecha_texto,
                                    int(
                                        semana_asistencia
                                    ),
                                    int(
                                        sesion_asistencia
                                    ),
                                    grupo_seleccionado,
                                    alumno,
                                    estado,
                                )
                            )


                            if resultado == "creado":

                                creados += 1


                            elif (
                                resultado
                                ==
                                "actualizado"
                            ):

                                actualizados += 1


                        except Exception as error:

                            errores.append(
                                f"{alumno}: "
                                f"{str(error)}"
                            )


                if errores:

                    st.error(
                        "Algunos registros no "
                        "pudieron guardarse."
                    )


                    with st.expander(
                        "Ver errores",
                        expanded=True,
                    ):

                        for error in errores:

                            st.write(
                                f"• {error}"
                            )


                else:

                    st.cache_data.clear()


                    if creados:

                        st.success(
                            f"✅ {creados} "
                            f"registros creados."
                        )


                    if actualizados:

                        st.info(
                            f"🔄 {actualizados} "
                            f"registros actualizados."
                        )


                    st.success(
                        "Asistencia guardada "
                        "correctamente."
                    )


                    st.session_state[
                        "asistencia_paso"
                    ] = 4


                    st.rerun()


    # =====================================================
    # PASO 4 · HISTORIAL
    # =====================================================

    else:

        st.subheader(
            "4. Historial"
        )


        try:

            df_asistencia = leer_hoja(
                "Asistencia"
            )


            columnas_asistencia = [
                "Fecha",
                "Semana",
                "Sesión",
                "Grupo",
                "Alumno",
                "Estado",
            ]


            columnas_faltantes = [
                columna
                for columna
                in columnas_asistencia
                if columna
                not in df_asistencia.columns
            ]


            if columnas_faltantes:

                st.error(
                    "La hoja Asistencia no tiene "
                    "todas las columnas necesarias."
                )


                for columna in (
                    columnas_faltantes
                ):

                    st.write(
                        f"• {columna}"
                    )


            else:

                df_asistencia[
                    "Grupo"
                ] = (
                    df_asistencia[
                        "Grupo"
                    ]
                    .astype(str)
                    .str.strip()
                )


                df_asistencia[
                    "Alumno"
                ] = (
                    df_asistencia[
                        "Alumno"
                    ]
                    .astype(str)
                    .str.strip()
                )


                df_asistencia[
                    "Estado"
                ] = (
                    df_asistencia[
                        "Estado"
                    ]
                    .astype(str)
                    .str.strip()
                )


                df_asistencia[
                    "Fecha"
                ] = (
                    df_asistencia[
                        "Fecha"
                    ]
                    .apply(
                        formatear_fecha_asistencia
                    )
                )


                df_asistencia_grupo = (
                    df_asistencia[
                        df_asistencia[
                            "Grupo"
                        ]
                        .str.lower()
                        ==
                        str(
                            grupo_seleccionado
                        )
                        .strip()
                        .lower()
                    ]
                    .copy()
                )


                if df_asistencia_grupo.empty:

                    st.info(
                        "Todavía no hay registros "
                        "de asistencia para "
                        f"{grupo_seleccionado}."
                    )


                else:

                    df_asistencia_grupo[
                        "Presente"
                    ] = (
                        df_asistencia_grupo[
                            "Estado"
                        ]
                        .str.lower()
                        .eq(
                            "presente"
                        )
                        .astype(int)
                    )


                    sesiones_grupo = (
                        df_asistencia_grupo[
                            [
                                "Fecha",
                                "Semana",
                                "Sesión",
                            ]
                        ]
                        .drop_duplicates()
                    )


                    total_sesiones_grupo = len(
                        sesiones_grupo
                    )


                    total_registros = len(
                        df_asistencia_grupo
                    )


                    total_presentes_historial = int(
                        df_asistencia_grupo[
                            "Presente"
                        ]
                        .sum()
                    )


                    asistencia_promedio = (
                        total_presentes_historial
                        /
                        total_registros
                        *
                        100
                        if total_registros > 0
                        else 0
                    )


                    col_a1, col_a2 = (
                        st.columns(
                            2
                        )
                    )


                    col_a1.metric(
                        "Sesiones",
                        total_sesiones_grupo,
                    )


                    col_a2.metric(
                        "Alumnos",
                        df_asistencia_grupo[
                            "Alumno"
                        ]
                        .nunique(),
                    )


                    st.metric(
                        "Asistencia promedio",
                        f"{asistencia_promedio:.1f}%",
                    )


                    resumen_asistencia = (
                        df_asistencia_grupo
                        .groupby(
                            "Alumno",
                            as_index=False,
                        )
                        .agg(
                            Sesiones=(
                                "Estado",
                                "count",
                            ),
                            Presentes=(
                                "Presente",
                                "sum",
                            ),
                        )
                    )


                    resumen_asistencia[
                        "Ausencias"
                    ] = (
                        resumen_asistencia[
                            "Sesiones"
                        ]
                        -
                        resumen_asistencia[
                            "Presentes"
                        ]
                    )


                    resumen_asistencia[
                        "Asistencia %"
                    ] = (
                        resumen_asistencia[
                            "Presentes"
                        ]
                        /
                        resumen_asistencia[
                            "Sesiones"
                        ]
                        *
                        100
                    ).round(
                        1
                    )


                    def clasificar_asistencia(
                        porcentaje
                    ):

                        if porcentaje >= 85:

                            return "🟢 Buena"


                        if porcentaje >= 70:

                            return "🟡 Atención"


                        return "🔴 Baja"


                    resumen_asistencia[
                        "Nivel"
                    ] = (
                        resumen_asistencia[
                            "Asistencia %"
                        ]
                        .apply(
                            clasificar_asistencia
                        )
                    )


                    resumen_asistencia = (
                        resumen_asistencia
                        .sort_values(
                            "Asistencia %",
                            ascending=False,
                        )
                        .reset_index(
                            drop=True
                        )
                    )


                    with st.expander(
                        "Asistencia por alumno",
                        expanded=True,
                    ):

                        st.dataframe(
                            resumen_asistencia[
                                [
                                    "Alumno",
                                    "Sesiones",
                                    "Presentes",
                                    "Ausencias",
                                    "Asistencia %",
                                    "Nivel",
                                ]
                            ],
                            use_container_width=True,
                            hide_index=True,
                        )


                    with st.expander(
                        "Historial reciente",
                        expanded=False,
                    ):

                        df_historial_visual = (
                            df_asistencia_grupo[
                                [
                                    "Fecha",
                                    "Semana",
                                    "Sesión",
                                    "Alumno",
                                    "Estado",
                                ]
                            ]
                            .copy()
                        )


                        df_historial_visual[
                            "Semana"
                        ] = pd.to_numeric(
                            df_historial_visual[
                                "Semana"
                            ],
                            errors="coerce",
                        )


                        df_historial_visual[
                            "Sesión"
                        ] = pd.to_numeric(
                            df_historial_visual[
                                "Sesión"
                            ],
                            errors="coerce",
                        )


                        st.dataframe(
                            df_historial_visual.tail(
                                30
                            ),
                            use_container_width=True,
                            hide_index=True,
                        )


        except Exception as error:

            st.error(
                "No se pudo cargar el "
                "historial de asistencia."
            )

            st.code(
                str(
                    error
                )
            )


        with st.container(
            key="nav_asistencia"
        ):

            col_back, col_new = (
                st.columns(
                    2
                )
            )


            if col_back.button(
                "← Confirmación",
                use_container_width=True,
                key="asistencia_back_4",
            ):

                st.session_state[
                    "asistencia_paso"
                ] = 3

                st.rerun()


            if col_new.button(
                "Nueva asistencia",
                type="primary",
                use_container_width=True,
                key="asistencia_nueva",
            ):

                for clave in [
                    "asistencia_fecha",
                    "asistencia_semana",
                    "asistencia_sesion",
                    "asistencia_presentes",
                ]:

                    st.session_state.pop(
                        clave,
                        None
                    )


                st.session_state[
                    "asistencia_paso"
                ] = 1


                st.rerun()
