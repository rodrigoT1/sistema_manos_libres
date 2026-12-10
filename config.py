# config.py
# Configuracion global del Sistema Inteligente de Asistencia (S.I.A.) - Edicion Pro 100%

import os
import json

# =====================================================================
# VISION Y CAMARA
# =====================================================================
CAMARA_ANCHO_CAPTURA = 1280
CAMARA_ALTO_CAPTURA = 720
CAMARA_ANCHO_PROCESO = 640
CAMARA_ALTO_PROCESO = 480
CAMARA_ANCHO_MOSTRAR = 780
CAMARA_ALTO_MOSTRAR = 560
CAMARA_FPS = 30
CAMARA_INDICE = 0
CAMARA_BUFFER = 1

PUNTOS_FACIALES = 468
PUNTO_NARIZ = 1
PUNTO_OJO_IZQ_REF = 263
PUNTO_OJO_DER_REF = 33

MP_DETECTION_CONF = 0.65
MP_TRACKING_CONF = 0.65

# =====================================================================
# FILTROS DE PRECISION (CERO TEMBLOR)
# =====================================================================
ONE_EURO_MIN_CUTOFF = 0.42
ONE_EURO_BETA = 0.055
ONE_EURO_D_CUTOFF = 1.0

KALMAN_Q_POS = 0.0015
KALMAN_Q_VEL = 0.014
KALMAN_R = 0.12

SG_VENTANA = 7
SG_ORDEN = 2

UMBRAL_TEMBLOR = 2.0
VENTANA_TEMBLOR = 14
TIEMPO_CONGELADO = 0.35

# =====================================================================
# CALIBRACION PROFESIONAL ADAPTATIVA
# =====================================================================
FRAMES_CALIBRACION_CURSOR = 35
FRAMES_CALIBRACION_GESTOS = 40
MARGEN_BOCA = 1.58
MARGEN_CEJAS = 1.38
MARGEN_SONRISA = 1.24
MARGEN_MINIMO_BOCA = 0.24
MARGEN_MINIMO_CEJAS = 0.036
MARGEN_MINIMO_SONRISA = 0.41

# =====================================================================
# CURSOR Y ZONA MUERTA ADAPTATIVA
# =====================================================================
ZONA_NEUTRA = 6
ZONA_NEUTRA_MAX = 60

SENSIBILIDAD_DEFECTO = 1.85
SENSIBILIDAD_MIN = 0.5
SENSIBILIDAD_MAX = 4.0

RANGO_NARIZ_X = 180
RANGO_NARIZ_Y = 130

# =====================================================================
# GESTOS Y COMBOS (CALIBRACION DE ALTA PRECISION)
# =====================================================================
UMBRAL_BOCA_ABIERTA = 0.34
UMBRAL_BOCA_RELEASE = 0.20
UMBRAL_CEJAS_LEVANTADAS = 0.056
UMBRAL_CEJAS_RELEASE = 0.038
UMBRAL_GUINO = 0.26
UMBRAL_GUINO_RELEASE = 0.15
UMBRAL_SONRISA = 0.43
UMBRAL_SONRISA_RELEASE = 0.36

FRAMES_CONFIRMACION = 3
BLOQUEO_GESTO = 0.65
VENTANA_SUAVIZADO = 4

TIEMPO_DOBLE_GUINO = 0.65
TIEMPO_OJOS_CERRADOS = 1.15
TIEMPO_COMBO_BOCA_CEJAS = 0.55

# =====================================================================
# VOZ
# =====================================================================
VOZ_ACTIVA = True
VOZ_VELOCIDAD = 155
VOZ_VOLUMEN = 1.0
VOZ_PREFERENCIAS = [
    "sabina", "es-mx", "es_mx", "raul", "raúl", "pablo", "jorge", "diego",
    "helena", "es-co", "es_co", "es-us", "es_us",
    "es-es", "es_es", "es-", "es_", "spanish", "español",
]

FRASES = {
    "BANO":       "Necesito ir al baño. Por favor, ayúdenme.",
    "SALIR":      "Quiero salir a tomar aire. Por favor, acompáñenme.",
    "ABURRIDO":   "Estoy aburrido. ¿Alguien puede hacerme compañía?",
    "TV":         "Quiero ver la televisión. Por favor, ayúdenme.",
    "EMERGENCIA": "Atención. Necesito ayuda urgente. Por favor, vengan.",
    "COMIDA":     "Tengo hambre. Me gustaría {comida}, por favor.",
    "LLAMADA":    "Por favor, llamen a {contacto}. Gracias.",
    "DORMIR":     "Quiero descansar un poco. Por favor, ayúdenme a acostarme.",
    "AGUA":       "Tengo sed. ¿Me pueden traer un vaso de agua, por favor?",
    "DOLOR":      "Me siento mal. Necesito atención médica, por favor.",
    "FRIO":       "Tengo frío. ¿Me pueden traer una manta, por favor?",
    "CALOR":      "Tengo calor. ¿Me pueden ayudar a refrescarme?",
    "MEDICINA":   "Es hora de mi medicina. Por favor, ayúdenme.",
    "GRACIAS":    "Muchas gracias por su ayuda.",
}

CONTACTOS = {
    "MAMA":     {"nombre": "mamá"},
    "PAPA":     {"nombre": "papá"},
    "HERMANO":  {"nombre": "mi hermano"},
    "CUIDADOR": {"nombre": "mi cuidador"},
}

MENU_COMIDAS = ["DESAYUNO", "ALMUERZO", "CENA", "SNACK"]
NOMBRES_COMIDA = {
    "DESAYUNO": "el desayuno",
    "ALMUERZO": "el almuerzo",
    "CENA":     "la cena",
    "SNACK":    "un snack",
}

# =====================================================================
# INTERFAZ Y PALETA PROFESIONAL (DARK SLATE & CYAN)
# =====================================================================
TITULO_VENTANA = "S.I.A. Pro  |  Sistema Inteligente de Asistencia"
ANCHO_VENTANA = 1480
ALTO_VENTANA = 920

COLOR_FONDO = "#060911"
COLOR_FONDO_2 = "#0a0f1c"
COLOR_PANEL = "#0e1525"
COLOR_PANEL_2 = "#152036"
COLOR_PANEL_3 = "#1e2d4a"
COLOR_BORDE = "#1f3252"
COLOR_BORDE_2 = "#2e4c7d"
COLOR_ACENTO = "#00e5ff"
COLOR_ACENTO_2 = "#00ffc8"
COLOR_ACENTO_3 = "#a855f7"
COLOR_TEXTO = "#f1f5f9"
COLOR_TEXTO_SEC = "#94a3b8"
COLOR_EXITO = "#10b981"
COLOR_ALERTA = "#f59e0b"
COLOR_ERROR = "#f43f5e"

COLOR_BOTON_ROJO = "#be123c"
COLOR_BOTON_VERDE = "#047857"
COLOR_BOTON_AZUL = "#0369a1"
COLOR_BOTON_NARANJA = "#c2410c"
COLOR_BOTON_MORADO = "#6d28d9"
COLOR_BOTON_CYAN = "#0e7490"
COLOR_BOTON_ROSA = "#be185d"

FUENTE_TITULO = ("Consolas", 24, "bold")
FUENTE_SUBTITULO = ("Consolas", 13, "bold")
FUENTE_TEXTO = ("Consolas", 11)
FUENTE_MONO = ("Consolas", 11)
FUENTE_BOTON = ("Consolas", 11, "bold")
FUENTE_PEQUENA = ("Consolas", 10)
FUENTE_TINY = ("Consolas", 9)
FUENTE_RELOJ = ("Consolas", 18, "bold")
FUENTE_GRANDE = ("Consolas", 16, "bold")

# =====================================================================
# PERFILES CLINICOS DE MOVIMIENTO
# =====================================================================
PERFILES = {
    "SENSIBLE":    {"sensibilidad": 2.35, "zona_neutra": 4,  "min_cutoff": 0.78, "rango_x": 145, "rango_y": 105},
    "EQUILIBRADO": {"sensibilidad": 1.85, "zona_neutra": 6,  "min_cutoff": 0.42, "rango_x": 180, "rango_y": 130},
    "SUAVE":       {"sensibilidad": 1.45, "zona_neutra": 10, "min_cutoff": 0.26, "rango_x": 215, "rango_y": 160},
    "TEMBLOR":     {"sensibilidad": 1.15, "zona_neutra": 15, "min_cutoff": 0.14, "rango_x": 255, "rango_y": 190},
}

ARCHIVO_CONFIG = "jarvis_config.json"


def guardar_configuracion(datos):
    try:
        with open(ARCHIVO_CONFIG, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)
        return True
    except Exception:
        return False


def cargar_configuracion():
    if not os.path.exists(ARCHIVO_CONFIG):
        return None
    try:
        with open(ARCHIVO_CONFIG, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None