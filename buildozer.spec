import pygame
import random
import sys
import math
import json
import os
import array

# --- CONFIGURACIÓN GENERAL ---
ANCHO = 580
ALTO = 800
FPS = 60
ARCHIVO_GUARDADO = "progreso_subida_v4.json"

# Colores
COLOR_TEXTO = (245, 245, 250)
COLOR_ORO = (255, 215, 0)
COLOR_ADMIN = (255, 100, 220)
COLOR_VERDE = (80, 230, 130)
COLOR_GRIS = (140, 150, 175)
COLOR_CIAN = (80, 220, 255)
COLOR_ROJO = (255, 85, 85)
COLOR_TIEMPO = (120, 210, 255)
COLOR_MITICO = (255, 145, 50)
COLOR_DIVINO = (210, 110, 255)

# Física base
GRAVEDAD = 0.50
FUERZA_SALTO_BASE = -14.2
VEL_LATERAL_BASE = 6.3

# Paquetes de la tienda de monedas
PAQUETES_MONEDAS = [
    {"id": "pack_s", "nombre": "Bolsa de Bronce", "monedas": 250, "precio_eur": "0.99 €", "bonus": "Ideal para empezar"},
    {"id": "pack_m", "nombre": "Cofre de Plata", "monedas": 1000, "precio_eur": "2.49 €", "bonus": "+25% Monedas extra"},
    {"id": "pack_l", "nombre": "Bóveda de Oro", "monedas": 3500, "precio_eur": "4.99 €", "bonus": "+40% Monedas extra"},
    {"id": "pack_xl", "nombre": "Tesoro del Multiverso", "monedas": 10000, "precio_eur": "9.99 €", "bonus": "Para dioses y titanes"},
]

# Gran Colección de 24 Personajes (Desde 0 hasta 25,000 monedas)
CATALOGO_PERSONAJES = [
    {
        "id": "astro",
        "nombre": "Astronauta",
        "precio": 0,
        "rareza": "Básico",
        "desc": "Traje espacial equilibrado.",
        "habilidad_txt": "Sin habilidad activa",
        "habilidad": None,
        "cooldown": 0,
        "color": (245, 245, 250),
        "visor": (60, 185, 255),
        "salto": 1.00,
        "velocidad": 1.00,
        "iman": 0,
        "anti_hielo": False,
        "planeo": False,
    },
    {
        "id": "ninja",
        "nombre": "Ninja Sombra",
        "precio": 60,
        "rareza": "Común",
        "desc": "+30% Velocidad lateral.",
        "habilidad_txt": "[E] Impulso rápido (8s)",
        "habilidad": "impulso",
        "cooldown": 480,
        "color": (45, 48, 58),
        "visor": (235, 55, 70),
        "salto": 1.02,
        "velocidad": 1.30,
        "iman": 0,
        "anti_hielo": False,
        "planeo": False,
    },
    {
        "id": "rana",
        "nombre": "Rana Cyber",
        "precio": 140,
        "rareza": "Común+",
        "desc": "+16% Potencia de salto.",
        "habilidad_txt": "[E] Super salto aéreo (9s)",
        "habilidad": "impulso",
        "cooldown": 540,
        "color": (60, 220, 110),
        "visor": (255, 50, 175),
        "salto": 1.16,
        "velocidad": 1.04,
        "iman": 0,
        "anti_hielo": False,
        "planeo": False,
    },
    {
        "id": "caballero",
        "nombre": "Caballero Real",
        "precio": 240,
        "rareza": "Raro",
        "desc": "+12% Salto y Anti-Hielo.",
        "habilidad_txt": "[E] Crear bloque bajo pies (10s)",
        "habilidad": "plataforma",
        "cooldown": 600,
        "color": (215, 185, 75),
        "visor": (235, 65, 65),
        "salto": 1.12,
        "velocidad": 1.08,
        "iman": 0,
        "anti_hielo": True,
        "planeo": False,
    },
    {
        "id": "pirata",
        "nombre": "Corsario Celeste",
        "precio": 350,
        "rareza": "Raro+",
        "desc": "Imán de monedas básico +15% Vel.",
        "habilidad_txt": "[E] Invocar monedas (11s)",
        "habilidad": "lluvia",
        "cooldown": 660,
        "color": (180, 50, 65),
        "visor": (255, 215, 70),
        "salto": 1.10,
        "velocidad": 1.15,
        "iman": 95,
        "anti_hielo": False,
        "planeo": False,
    },
    {
        "id": "jetbot",
        "nombre": "Jet-Bot X",
        "precio": 480,
        "rareza": "Épico",
        "desc": "+15% Salto y +26% Velocidad.",
        "habilidad_txt": "[E] Propulsión vertical (8s)",
        "habilidad": "impulso",
        "cooldown": 480,
        "color": (85, 175, 255),
        "visor": (255, 230, 60),
        "salto": 1.15,
        "velocidad": 1.26,
        "iman": 65,
        "anti_hielo": False,
        "planeo": False,
    },
    {
        "id": "vampiro",
        "nombre": "Conde Nocturno",
        "precio": 620,
        "rareza": "Épico+",
        "desc": "Caída lenta (planeo) + Imán.",
        "habilidad_txt": "[E] Teletransporte arriba (9s)",
        "habilidad": "teleport",
        "cooldown": 540,
        "color": (125, 45, 75),
        "visor": (255, 50, 50),
        "salto": 1.14,
        "velocidad": 1.20,
        "iman": 100,
        "anti_hielo": False,
        "planeo": True,
    },
    {
        "id": "mago",
        "nombre": "Archimago Arcano",
        "precio": 780,
        "rareza": "Épico++",
        "desc": "Planeo suave y Anti-Hielo.",
        "habilidad_txt": "[E] Onda Sísmica segura (10s)",
        "habilidad": "onda_sismica",
        "cooldown": 600,
        "color": (95, 75, 225),
        "visor": (110, 240, 255),
        "salto": 1.18,
        "velocidad": 1.18,
        "iman": 115,
        "anti_hielo": True,
        "planeo": True,
    },
    {
        "id": "fenix",
        "nombre": "Fénix Solar",
        "precio": 950,
        "rareza": "Legendario",
        "desc": "+22% Salto, +22% Vel. e Imán.",
        "habilidad_txt": "[E] Escudo Fénix rescate (14s)",
        "habilidad": "escudo_fenix",
        "cooldown": 840,
        "color": (255, 115, 25),
        "visor": (255, 245, 140),
        "salto": 1.22,
        "velocidad": 1.22,
        "iman": 140,
        "anti_hielo": True,
        "planeo": False,
    },
    {
        "id": "samurai",
        "nombre": "Samurái Neón",
        "precio": 1150,
        "rareza": "Legendario+",
        "desc": "+24% Salto, +34% Vel. y Anti-Hielo.",
        "habilidad_txt": "[E] Corte temporal 3.5s (10s)",
        "habilidad": "tiempo",
        "cooldown": 600,
        "color": (40, 225, 210),
        "visor": (255, 60, 150),
        "salto": 1.24,
        "velocidad": 1.34,
        "iman": 120,
        "anti_hielo": True,
        "planeo": False,
    },
    {
        "id": "valquiria",
        "nombre": "Valquiria Áurea",
        "precio": 1400,
        "rareza": "Mítico",
        "desc": "Alas de planeo + Imán amplio.",
        "habilidad_txt": "[E] Lluvia de oro (9s)",
        "habilidad": "lluvia",
        "cooldown": 540,
        "color": (255, 215, 85),
        "visor": (255, 255, 255),
        "salto": 1.25,
        "velocidad": 1.28,
        "iman": 160,
        "anti_hielo": True,
        "planeo": True,
    },
    {
        "id": "cronos",
        "nombre": "Guardián Cronos",
        "precio": 1700,
        "rareza": "Mítico+",
        "desc": "Maestro del tiempo +26% Salto.",
        "habilidad_txt": "[E] PARAR EL TIEMPO 3.5s (8s)",
        "habilidad": "tiempo",
        "cooldown": 480,
        "color": (70, 195, 240),
        "visor": (255, 225, 90),
        "salto": 1.26,
        "velocidad": 1.26,
        "iman": 155,
        "anti_hielo": True,
        "planeo": True,
    },
    {
        "id": "dragon",
        "nombre": "Dragón Estelar",
        "precio": 2050,
        "rareza": "Ancestral",
        "desc": "+28% Salto, Planeo e Imán alto.",
        "habilidad_txt": "[E] Convertir a Muelles (10s)",
        "habilidad": "muelles",
        "cooldown": 600,
        "color": (55, 195, 130),
        "visor": (255, 215, 50),
        "salto": 1.28,
        "velocidad": 1.30,
        "iman": 180,
        "anti_hielo": True,
        "planeo": True,
    },
    {
        "id": "cosmico",
        "nombre": "Entidad Cósmica",
        "precio": 2450,
        "rareza": "Divino",
        "desc": "+32% Salto, +36% Vel. y Super Imán.",
        "habilidad_txt": "[E] Agujero Blanco 4s (9s)",
        "habilidad": "agujero_blanco",
        "cooldown": 540,
        "color": (165, 75, 255),
        "visor": (90, 255, 245),
        "salto": 1.32,
        "velocidad": 1.36,
        "iman": 215,
        "anti_hielo": True,
        "planeo": True,
    },
    {
        "id": "omega",
        "nombre": "Emperador Omega",
        "precio": 2900,
        "rareza": "Supremo",
        "desc": "Control temporal e impulso.",
        "habilidad_txt": "[E] Parar Tiempo + Impulso (7s)",
        "habilidad": "tiempo_impulso",
        "cooldown": 420,
        "color": (255, 65, 145),
        "visor": (255, 245, 120),
        "salto": 1.35,
        "velocidad": 1.40,
        "iman": 240,
        "anti_hielo": True,
        "planeo": True,
    },
    # --- NUEVOS PERSONAJES AVANZADOS Y MUY COSTOSOS ---
    {
        "id": "titan",
        "nombre": "Titán Cuántico",
        "precio": 3600,
        "rareza": "Cuántico",
        "desc": "+37% Salto y Onda Sísmica rápida.",
        "habilidad_txt": "[E] Onda Sísmica + Impulso (7s)",
        "habilidad": "onda_sismica",
        "cooldown": 420,
        "color": (45, 145, 255),
        "visor": (120, 255, 190),
        "salto": 1.37,
        "velocidad": 1.42,
        "iman": 260,
        "anti_hielo": True,
        "planeo": True,
    },
    {
        "id": "serafin",
        "nombre": "Serafín Estelar",
        "precio": 4500,
        "rareza": "Celestial",
        "desc": "Alas de luz y resurrección fénix.",
        "habilidad_txt": "[E] Escudo Fénix + Lluvia (10s)",
        "habilidad": "escudo_fenix",
        "cooldown": 600,
        "color": (255, 235, 165),
        "visor": (95, 220, 255),
        "salto": 1.39,
        "velocidad": 1.44,
        "iman": 285,
        "anti_hielo": True,
        "planeo": True,
    },
    {
        "id": "vacio",
        "nombre": "Deidad del Vacío",
        "precio": 5800,
        "rareza": "Abisal",
        "desc": "Gravedad oscura y salto teletransportado.",
        "habilidad_txt": "[E] Mega Teletransporte +350m (7s)",
        "habilidad": "mega_teleport",
        "cooldown": 420,
        "color": (75, 35, 130),
        "visor": (255, 70, 210),
        "salto": 1.41,
        "velocidad": 1.46,
        "iman": 310,
        "anti_hielo": True,
        "planeo": True,
    },
    {
        "id": "arquitecto",
        "nombre": "Arquitecto Astral",
        "precio": 7500,
        "rareza": "Astral",
        "desc": "Manipula toda la estructura del nivel.",
        "habilidad_txt": "[E] Todos los bloques a Muelles (8s)",
        "habilidad": "muelles",
        "cooldown": 480,
        "color": (35, 215, 185),
        "visor": (255, 230, 90),
        "salto": 1.43,
        "velocidad": 1.48,
        "iman": 340,
        "anti_hielo": True,
        "planeo": True,
    },
    {
        "id": "supernova",
        "nombre": "Señor Supernova",
        "precio": 9500,
        "rareza": "Cósmico+",
        "desc": "Explosión solar e imán de pantalla.",
        "habilidad_txt": "[E] Agujero Blanco + Impulso (7s)",
        "habilidad": "agujero_blanco",
        "cooldown": 420,
        "color": (255, 95, 45),
        "visor": (255, 255, 190),
        "salto": 1.45,
        "velocidad": 1.50,
        "iman": 380,
        "anti_hielo": True,
        "planeo": True,
    },
    {
        "id": "infinito",
        "nombre": "Avatar del Infinito",
        "precio": 12500,
        "rareza": "Trascendente",
        "desc": "+48% Salto y control absoluto del reloj.",
        "habilidad_txt": "[E] Tiempo Detenido + Lluvia (6s)",
        "habilidad": "tiempo_lluvia",
        "cooldown": 360,
        "color": (120, 90, 255),
        "visor": (95, 255, 255),
        "salto": 1.48,
        "velocidad": 1.54,
        "iman": 420,
        "anti_hielo": True,
        "planeo": True,
    },
    {
        "id": "soberano",
        "nombre": "Soberano Dimensional",
        "precio": 16000,
        "rareza": "Eterno",
        "desc": "Velocidad y salto cercanos al límite.",
        "habilidad_txt": "[E] Mega Teletransporte + Escudo (7s)",
        "habilidad": "mega_teleport",
        "cooldown": 420,
        "color": (235, 50, 120),
        "visor": (255, 225, 80),
        "salto": 1.51,
        "velocidad": 1.58,
        "iman": 460,
        "anti_hielo": True,
        "planeo": True,
    },
    {
        "id": "primordial",
        "nombre": "Ente Primordial",
        "precio": 20000,
        "rareza": "Primordial",
        "desc": "Energía pura anterior al universo.",
        "habilidad_txt": "[E] Onda Sísmica + Agujero Blanco (6s)",
        "habilidad": "onda_agujero",
        "cooldown": 360,
        "color": (255, 185, 45),
        "visor": (255, 255, 255),
        "salto": 1.54,
        "velocidad": 1.62,
        "iman": 520,
        "anti_hielo": True,
        "planeo": True,
    },
    {
        "id": "multiverso",
        "nombre": "Dios del Multiverso",
        "precio": 25000,
        "rareza": "OMNIPOTENTE",
        "desc": "El ser definitivo. Domina tiempo y espacio.",
        "habilidad_txt": "[E] OMNIPOTENCIA TOTAL (5s)",
        "habilidad": "omnipotencia",
        "cooldown": 300,
        "color": (255, 255, 255),
        "visor": (255, 70, 220),
        "salto": 1.60,
        "velocidad": 1.68,
        "iman": 650,
        "anti_hielo": True,
        "planeo": True,
    },
]


class GestorSonido:
    """Sintetizador procedural de sonidos en tiempo real sin archivos externos."""

    def __init__(self):
        self.activo = False
        try:
            pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=512)
            self.activo = True
            self.sonido_salto = self._crear_tono(260, 520, 0.11, tipo="sine", vol=0.22)
            self.sonido_muelle = self._crear_tono(300, 920, 0.22, tipo="sine", vol=0.28)
            self.sonido_hielo = self._crear_tono(780, 1050, 0.09, tipo="sine", vol=0.18)
            self.sonido_moneda = self._crear_moneda()
            self.sonido_romper = self._crear_rotura_madera()
            self.sonido_tiempo = self._crear_tono(680, 140, 0.42, tipo="sine", vol=0.32)
            self.sonido_habilidad = self._crear_tono(340, 860, 0.26, tipo="square", vol=0.20)
            self.sonido_compra = self._crear_moneda(doble=True)
            self.sonido_sismo = self._crear_tono(160, 65, 0.35, tipo="square", vol=0.26)
        except Exception:
            self.activo = False

    def _crear_tono(self, f_ini, f_fin, duracion, tipo="sine", vol=0.25):
        rate = 22050
        n = int(rate * duracion)
        buf = array.array("h")
        fase = 0.0
        for i in range(n):
            t = i / n
            freq = f_ini + (f_fin - f_ini) * t
            fase += (2.0 * math.pi * freq) / rate
            val = math.sin(fase) if tipo == "sine" else (1.0 if math.sin(fase) >= 0 else -1.0)
            env = (1.0 - t) ** 1.4
            buf.append(int(val * env * 32767 * vol))
        return pygame.mixer.Sound(buffer=buf)

    def _crear_moneda(self, doble=False):
        rate = 22050
        dur = 0.24 if doble else 0.16
        n = int(rate * dur)
        buf = array.array("h")
        fase = 0.0
        for i in range(n):
            t = i / n
            freq = 987.77 if t < 0.35 else 1318.51
            fase += (2.0 * math.pi * freq) / rate
            val = math.sin(fase) + 0.3 * math.sin(fase * 2)
            env = (1.0 - t) ** 1.5
            buf.append(int(max(-1.0, min(1.0, val * 0.7)) * env * 32767 * 0.25))
        return pygame.mixer.Sound(buffer=buf)

    def _crear_rotura_madera(self):
        rate = 22050
        n = int(rate * 0.22)
        buf = array.array("h")
        for i in range(n):
            t = i / n
            golpe1 = math.exp(-((t - 0.08) ** 2) / 0.004)
            golpe2 = math.exp(-((t - 0.45) ** 2) / 0.012) * 0.85
            env = golpe1 + golpe2
            ruido = random.uniform(-1.0, 1.0)
            grave = math.sin(2.0 * math.pi * (150 - 70 * t) * (i / rate))
            muestra = (ruido * 0.65 + grave * 0.55) * env
            buf.append(int(max(-1.0, min(1.0, muestra)) * 32767 * 0.42))
        return pygame.mixer.Sound(buffer=buf)

    def tocar(self, nombre):
        if not self.activo:
            return
        mapa = {
            "salto": self.sonido_salto,
            "muelle": self.sonido_muelle,
            "hielo": self.sonido_hielo,
            "moneda": self.sonido_moneda,
            "romper": self.sonido_romper,
            "tiempo": self.sonido_tiempo,
            "habilidad": self.sonido_habilidad,
            "compra": self.sonido_compra,
            "sismo": self.sonido_sismo,
        }
        snd = mapa.get(nombre)
        if snd:
            snd.play()


def cargar_progreso():
    if os.path.exists(ARCHIVO_GUARDADO):
        try:
            with open(ARCHIVO_GUARDADO, "r", encoding="utf-8") as f:
                datos = json.load(f)
                desbloqueados = datos.get("desbloqueados", ["astro"])
                if not desbloqueados:
                    desbloqueados = ["astro"]
                equipado = datos.get("equipado", "astro")
                if equipado not in desbloqueados:
                    equipado = desbloqueados[0]
                return {
                    "monedas": datos.get("monedas", 0),
                    "record_altura": datos.get("record_altura", 0),
                    "desbloqueados": desbloqueados,
                    "equipado": equipado,
                }
        except Exception:
            pass
    return {"monedas": 0, "record_altura": 0, "desbloqueados": ["astro"], "equipado": "astro"}


def guardar_progreso(progreso):
    try:
        with open(ARCHIVO_GUARDADO, "w", encoding="utf-8") as f:
            json.dump(progreso, f, indent=2)
    except Exception:
        pass


def dibujar_personaje_detallado(
    superficie,
    datos,
    tam=52,
    tick=0,
    dir_x=0,
    vel_y=0,
    modo_propulsion=False,
    tiempo_parado=False,
    escudo_fenix=False,
):
    superficie.fill((0, 0, 0, 0))
    pid = datos["id"]
    cx = tam // 2
    s = tam / 52.0

    def sc(val):
        return int(round(val * s))

    estiramiento = sc(3) if (vel_y < -4 or modo_propulsion) else (-sc(2) if vel_y > 5 else 0)
    desp_ojo = sc(dir_x * 2)

    if escudo_fenix:
        pygame.draw.circle(superficie, (255, 140, 40, 85), (cx, cx), sc(25))
        pygame.draw.circle(superficie, (255, 220, 90), (cx, cx), sc(24), width=max(1, sc(2)))

    if tiempo_parado:
        pygame.draw.circle(superficie, (100, 215, 255, 90), (cx, cx), sc(24))
        pygame.draw.circle(superficie, (200, 245, 255), (cx, cx), sc(23), width=max(1, sc(2)))

    if modo_propulsion:
        llama_admin = sc(random.randint(15, 24))
        pygame.draw.polygon(superficie, (255, 60, 180), [(sc(11), sc(40)), (sc(41), sc(40)), (cx, sc(40) + llama_admin)])
        pygame.draw.polygon(superficie, (90, 240, 255), [(sc(17), sc(40)), (sc(35), sc(40)), (cx, sc(40) + llama_admin // 2)])

    c_main = datos["color"]
    c_vis = datos["visor"]

    if pid in ("astro", "jetbot", "cronos", "titan"):
        pygame.draw.rect(superficie, (120, 135, 160), (sc(6), sc(17), sc(40), sc(22)), border_radius=sc(7))
        if vel_y < -2:
            lh = sc(random.randint(7, 13))
            pygame.draw.polygon(superficie, (255, 140, 30), [(sc(14), sc(41)), (sc(20), sc(41)), (sc(17), sc(41) + lh)])
            pygame.draw.polygon(superficie, (255, 140, 30), [(sc(32), sc(41)), (sc(38), sc(41)), (sc(35), sc(41) + lh)])
        pygame.draw.rect(superficie, c_main, (sc(10), sc(7) - estiramiento, sc(32), sc(34) + estiramiento), border_radius=sc(12))
        pygame.draw.rect(superficie, (30, 45, 75), (sc(13) + desp_ojo, sc(12), sc(26), sc(14)), border_radius=sc(6))
        pygame.draw.rect(superficie, c_vis, (sc(14) + desp_ojo, sc(13), sc(24), sc(11)), border_radius=sc(5))
        pygame.draw.ellipse(superficie, (240, 255, 255), (sc(17) + desp_ojo, sc(15), sc(9), sc(4)))
        if pid in ("cronos", "titan"):
            pygame.draw.circle(superficie, COLOR_ORO, (cx, sc(33)), sc(6))
            pygame.draw.circle(superficie, (25, 35, 55), (cx, sc(33)), sc(4))
            pygame.draw.line(superficie, COLOR_ORO, (cx, sc(33)), (cx, sc(30)), max(1, sc(1)))
            pygame.draw.line(superficie, COLOR_ORO, (cx, sc(33)), (cx + sc(3), sc(33)), max(1, sc(1)))

    elif pid in ("ninja", "samurai", "caballero", "pirata", "soberano"):
        onda = int(math.sin(tick * 0.25) * sc(3))
        if pid in ("caballero", "pirata", "soberano"):
            c_capa = COLOR_ORO if pid == "soberano" else (180, 35, 50)
            pygame.draw.polygon(superficie, c_capa, [(sc(12), sc(20)), (sc(40), sc(20)), (sc(44), sc(45)), (sc(8), sc(45))])
        else:
            lado = sc(41) if dir_x <= 0 else sc(11)
            dc = sc(9) if dir_x <= 0 else -sc(9)
            pygame.draw.polygon(superficie, c_vis, [(lado, sc(16)), (lado + dc, sc(13) + onda), (lado + dc, sc(20) + onda)])

        pygame.draw.rect(superficie, c_main, (sc(11), sc(9) - estiramiento, sc(30), sc(33) + estiramiento), border_radius=sc(10))
        if pid == "pirata":
            pygame.draw.ellipse(superficie, (30, 30, 38), (sc(5), sc(7), sc(42), sc(9)))
            pygame.draw.circle(superficie, COLOR_ORO, (cx, sc(10)), sc(3))
        elif pid in ("samurai", "soberano"):
            pygame.draw.polygon(superficie, c_vis, [(sc(14), sc(10)), (sc(7), sc(2)), (sc(19), sc(8))])
            pygame.draw.polygon(superficie, c_vis, [(sc(38), sc(10)), (sc(45), sc(2)), (sc(33), sc(8))])
        elif pid == "caballero":
            pygame.draw.polygon(superficie, (235, 55, 65), [(cx, sc(2)), (sc(17), sc(9)), (sc(35), sc(9))])

        pygame.draw.rect(superficie, c_vis, (sc(14) + desp_ojo, sc(17), sc(24), sc(7)), border_radius=sc(3))
        pygame.draw.rect(superficie, (255, 255, 255), (sc(17) + desp_ojo, sc(19), sc(6), sc(3)))
        pygame.draw.rect(superficie, (255, 255, 255), (sc(29) + desp_ojo, sc(19), sc(6), sc(3)))

    elif pid in ("vampiro", "fenix", "dragon", "valquiria", "mago", "serafin", "supernova"):
        aleteo = int(math.sin(tick * 0.28) * sc(5))
        c_ala = c_vis if pid in ("valquiria", "fenix", "serafin", "supernova") else c_main
        pygame.draw.polygon(superficie, c_ala, [(sc(11), sc(20)), (sc(1), sc(12) + aleteo), (sc(6), sc(32))])
        pygame.draw.polygon(superficie, c_ala, [(sc(41), sc(20)), (sc(51), sc(12) + aleteo), (sc(46), sc(32))])
        if pid == "serafin":
            # Segundo par de alas celestiales
            pygame.draw.polygon(superficie, COLOR_ORO, [(sc(12), sc(26)), (sc(3), sc(28) - aleteo), (sc(9), sc(40))])
            pygame.draw.polygon(superficie, COLOR_ORO, [(sc(40), sc(26)), (sc(49), sc(28) - aleteo), (sc(43), sc(40))])
        pygame.draw.ellipse(superficie, c_main, (sc(11), sc(9) - estiramiento, sc(30), sc(33) + estiramiento))
        if pid == "mago":
            pygame.draw.polygon(superficie, (65, 45, 180), [(cx, sc(0)), (sc(10), sc(13)), (sc(42), sc(13))])
            pygame.draw.ellipse(superficie, (65, 45, 180), (sc(6), sc(10), sc(40), sc(6)))
        elif pid in ("dragon", "valquiria", "serafin"):
            pygame.draw.polygon(superficie, COLOR_ORO, [(sc(16), sc(10)), (sc(12), sc(2)), (sc(21), sc(9))])
            pygame.draw.polygon(superficie, COLOR_ORO, [(sc(36), sc(10)), (sc(40), sc(2)), (sc(31), sc(9))])

        pygame.draw.circle(superficie, c_vis, (sc(20) + desp_ojo, sc(19)), sc(3))
        pygame.draw.circle(superficie, c_vis, (sc(32) + desp_ojo, sc(19)), sc(3))

    else:
        # Rana y Deidades Cósmicas / Omnipotentes
        pulso = int(math.sin(tick * 0.16) * sc(2))
        if pid in ("cosmico", "omega", "vacio", "arquitecto", "infinito", "primordial", "multiverso"):
            pygame.draw.circle(superficie, (*c_main, 95), (cx, cx), sc(22) + pulso)
            pygame.draw.ellipse(superficie, c_vis, (sc(3), sc(20), sc(46), sc(11)), width=max(1, sc(2)))
        if pid == "multiverso":
            # Doble anillo dimensional cruzado
            pygame.draw.ellipse(superficie, COLOR_ORO, (sc(6), sc(14), sc(40), sc(22)), width=max(1, sc(2)))
        pygame.draw.circle(superficie, c_main, (cx, cx), sc(16))
        if pid == "rana":
            pygame.draw.circle(superficie, c_main, (sc(17), sc(11)), sc(7))
            pygame.draw.circle(superficie, c_main, (sc(35), sc(11)), sc(7))
            pygame.draw.rect(superficie, c_vis, (sc(11), sc(8), sc(30), sc(7)), border_radius=sc(4))
        elif pid in ("omega", "infinito", "primordial", "multiverso"):
            pygame.draw.polygon(superficie, COLOR_ORO, [(sc(15), sc(9)), (sc(18), sc(2)), (cx, sc(7)), (sc(34), sc(2)), (sc(37), sc(9))])
        c_pupila = (25, 25, 40) if pid == "multiverso" else (255, 255, 255)
        pygame.draw.circle(superficie, c_pupila, (sc(20) + desp_ojo, sc(21)), sc(3))
        pygame.draw.circle(superficie, c_pupila, (sc(32) + desp_ojo, sc(21)), sc(3))


class Particula:
    def __init__(self, x, y, color, vel_x=None, vel_y=None, vida=25, radio=4):
        self.x = float(x)
        self.y = float(y)
        self.color = color
        self.vel_x = vel_x if vel_x is not None else random.uniform(-2.8, 2.8)
        self.vel_y = vel_y if vel_y is not None else random.uniform(-3.2, 0.8)
        self.vida = vida
        self.vida_max = vida
        self.radio = radio

    def update(self):
        self.x += self.vel_x
        self.y += self.vel_y
        self.vel_y += 0.14
        self.vida -= 1

    def draw(self, pantalla):
        if self.vida > 0:
            r_actual = max(1, int(self.radio * (self.vida / self.vida_max)))
            pygame.draw.circle(pantalla, self.color, (int(self.x), int(self.y)), r_actual)


class FondoGalaxiasYBiomas:
    """Gestiona 10 biomas y galaxias progresivas con objetos celestes en paralaje."""

    TRAMOS_COLOR = [
        (0, (42, 145, 235)),
        (600, (215, 105, 75)),
        (1200, (48, 52, 72)),
        (1800, (18, 65, 75)),
        (2400, (15, 28, 85)),
        (3000, (10, 12, 26)),
        (4500, (38, 14, 58)),
        (6500, (12, 36, 54)),
        (9000, (18, 10, 14)),
        (12000, (22, 34, 28)),
    ]

    def __init__(self):
        self.estrellas = [
            [random.randint(0, ANCHO), random.randint(0, ALTO), random.randint(1, 3), random.uniform(0, 6.28), random.uniform(0.15, 0.6)]
            for _ in range(95)
        ]
        self.nubes = [
            [random.randint(0, ANCHO), random.randint(0, ALTO), random.randint(75, 130)]
            for _ in range(6)
        ]
        self.nebulosas = [
            [random.randint(0, ANCHO), random.randint(0, ALTO), random.randint(130, 210), random.choice([(170, 50, 220, 42), (255, 70, 150, 38), (60, 190, 230, 38)])]
            for _ in range(5)
        ]
        self.galaxias = [
            [random.randint(60, ANCHO - 60), random.randint(100, ALTO - 100), random.uniform(0, 6.28), random.choice([(110, 230, 255), (255, 190, 110), (210, 130, 255)])]
            for _ in range(3)
        ]
        self.cometas = []

    def obtener_nombre_bioma(self, altura):
        if altura < 600:
            return "Pradera Celeste"
        elif altura < 1200:
            return "Atardecer Dorado"
        elif altura < 1800:
            return "Tormenta Eléctrica"
        elif altura < 2400:
            return "Aurora Boreal"
        elif altura < 3000:
            return "Estratosfera"
        elif altura < 4500:
            return "Órbita Sistema Solar"
        elif altura < 6500:
            return "Nebulosa de Orión"
        elif altura < 9000:
            return "Galaxia Andrómeda"
        elif altura < 12000:
            return "Cúmulo Agujero Negro"
        else:
            return "Dimensión Celestial"

    def _calcular_color_fondo(self, altura):
        tramos = self.TRAMOS_COLOR
        if altura >= tramos[-1][0]:
            return tramos[-1][1]
        for i in range(len(tramos) - 1):
            h0, c0 = tramos[i]
            h1, c1 = tramos[i + 1]
            if h0 <= altura < h1:
                t = (altura - h0) / (h1 - h0)
                return (
                    int(c0[0] * (1 - t) + c1[0] * t),
                    int(c0[1] * (1 - t) + c1[1] * t),
                    int(c0[2] * (1 - t) + c1[2] * t),
                )
        return tramos[0][1]

    def desplazar_paralaje(self, desplazamiento):
        factor = desplazamiento * 0.28
        for est in self.estrellas:
            est[1] = (est[1] + factor * est[4]) % ALTO
        for neb in self.nebulosas:
            neb[1] += factor * 0.6
            if neb[1] > ALTO + 120:
                neb[1] = -120
                neb[0] = random.randint(0, ANCHO)
        for gal in self.galaxias:
            gal[1] += factor * 0.45
            if gal[1] > ALTO + 90:
                gal[1] = -90
                gal[0] = random.randint(60, ANCHO - 60)

    def _dibujar_galaxia_espiral(self, pantalla, cx, cy, angulo, color):
        pygame.draw.circle(pantalla, (255, 250, 220), (int(cx), int(cy)), 6)
        for brazo in range(2):
            base_ang = angulo + brazo * math.pi
            for p in range(1, 18):
                radio = p * 2.6
                theta = base_ang + p * 0.28
                px = int(cx + math.cos(theta) * radio)
                py = int(cy + math.sin(theta) * radio * 0.55)
                pygame.draw.circle(pantalla, color, (px, py), 2 if p < 10 else 1)

    def actualizar_y_dibujar(self, pantalla, altura, tick, tiempo_parado=False):
        pantalla.fill(self._calcular_color_fondo(altura))

        if altura < 650:
            sol_y = int(100 + altura * 0.35)
            pygame.draw.circle(pantalla, (255, 240, 150), (ANCHO - 85, sol_y), 38)
            pygame.draw.circle(pantalla, (255, 252, 220), (ANCHO - 85, sol_y), 27)

        if altura < 1800:
            c_nube = (255, 255, 255, 185) if altura < 600 else ((255, 195, 155, 165) if altura < 1200 else (32, 35, 48, 200))
            for nube in self.nubes:
                w = nube[2]
                surf_nube = pygame.Surface((w, 42), pygame.SRCALPHA)
                pygame.draw.ellipse(surf_nube, c_nube, (0, 14, w, 24))
                pygame.draw.ellipse(surf_nube, c_nube, (10, 5, int(w * 0.65), 30))
                if not tiempo_parado:
                    nube[0] += 0.4
                if nube[0] > ANCHO:
                    nube[0] = -w
                pantalla.blit(surf_nube, (int(nube[0]), int(nube[1])))

        if 1200 <= altura < 1800 and not tiempo_parado and random.random() < 0.015:
            rx = random.randint(60, ANCHO - 60)
            pygame.draw.line(pantalla, (220, 240, 255), (rx, 0), (rx - 18, 130), 3)
            pygame.draw.line(pantalla, (220, 240, 255), (rx - 18, 130), (rx + 12, 260), 2)

        if 1750 <= altura < 2450:
            surf_aurora = pygame.Surface((ANCHO, 180), pygame.SRCALPHA)
            puntos = [(x, 80 + int(math.sin(x * 0.015 + tick * 0.04) * 35)) for x in range(0, ANCHO + 20, 20)]
            if len(puntos) > 1:
                pygame.draw.lines(surf_aurora, (60, 255, 175, 75), False, puntos, 18)
            pantalla.blit(surf_aurora, (0, 110))

        if altura >= 2300:
            brillo_base = min(255, int(255 * ((altura - 2300) / 600)))
            for est in self.estrellas:
                x, y, tam, fase, _ = est
                parpadeo = 0.72 + 0.28 * math.sin(tick * 0.08 + fase)
                c = int(brillo_base * parpadeo)
                color_est = (min(255, int(c * 1.1)), c, int(c * 0.75)) if altura >= 12000 else (c, c, min(255, int(c * 1.1)))
                pygame.draw.circle(pantalla, color_est, (int(x), int(y)), tam)

        if 3000 <= altura < 4600:
            offset_p = int((altura - 3000) * 0.12)
            pygame.draw.circle(pantalla, (95, 70, 170), (95, 155 + offset_p), 36)
            pygame.draw.circle(pantalla, (130, 95, 210), (88, 148 + offset_p), 27)
            pygame.draw.ellipse(pantalla, (195, 180, 250), (38, 146 + offset_p, 114, 18), width=3)
            pygame.draw.circle(pantalla, (210, 95, 65), (ANCHO - 85, 280 + offset_p), 20)

        if altura >= 4400:
            for neb in self.nebulosas:
                nx, ny, radio, col = neb
                surf_neb = pygame.Surface((radio * 2, radio), pygame.SRCALPHA)
                pygame.draw.ellipse(surf_neb, col, (0, 0, radio * 2, radio))
                pygame.draw.ellipse(surf_neb, (col[0], col[1], col[2], col[3] // 2), (radio // 4, radio // 6, int(radio * 1.5), int(radio * 0.7)))
                pantalla.blit(surf_neb, (int(nx - radio), int(ny - radio // 2)))

        if altura >= 6400:
            for gal in self.galaxias:
                if not tiempo_parado:
                    gal[2] += 0.012
                self._dibujar_galaxia_espiral(pantalla, gal[0], gal[1], gal[2], gal[3])

        if 9000 <= altura < 12100:
            bx, by = ANCHO // 2, 240 + int(math.sin(tick * 0.02) * 15)
            pygame.draw.ellipse(pantalla, (255, 130, 40), (bx - 95, by - 22, 190, 44), width=5)
            pygame.draw.ellipse(pantalla, (255, 220, 110), (bx - 75, by - 16, 150, 32), width=3)
            pygame.draw.circle(pantalla, (0, 0, 0), (bx, by), 36)
            pygame.draw.circle(pantalla, (255, 180, 80), (bx, by), 37, width=2)

        if altura >= 3500 and not tiempo_parado and len(self.cometas) < 2 and random.random() < 0.018:
            self.cometas.append([random.randint(-40, ANCHO // 2), random.randint(40, 350), random.uniform(5.5, 8.5), random.uniform(2.5, 4.5)])

        for com in self.cometas[:]:
            if not tiempo_parado:
                com[0] += com[2]
                com[1] += com[3]
            cx, cy = int(com[0]), int(com[1])
            pygame.draw.line(pantalla, (160, 230, 255), (cx, cy), (cx - int(com[2] * 5), cy - int(com[3] * 5)), 3)
            pygame.draw.circle(pantalla, (255, 255, 255), (cx, cy), 4)
            if cx > ANCHO + 60 or cy > ALTO + 60:
                self.cometas.remove(com)

        if tiempo_parado:
            filtro = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
            filtro.fill((70, 180, 255, 45))
            pantalla.blit(filtro, (0, 0))


class Jugador(pygame.sprite.Sprite):
    def __init__(self, datos_personaje):
        super().__init__()
        self.datos = datos_personaje
        self.image = pygame.Surface((52, 52), pygame.SRCALPHA)
        dibujar_personaje_detallado(self.image, datos_personaje, tam=52)
        self.rect = self.image.get_rect(center=(ANCHO // 2, ALTO - 105))
        self.vel_y = 0
        self.vel_x = 0
        self.dir_x = 0
        self.en_hielo = False

        self.fuerza_salto = FUERZA_SALTO_BASE * datos_personaje["salto"]
        self.vel_max = VEL_LATERAL_BASE * datos_personaje["velocidad"]
        self.radio_iman = datos_personaje["iman"]
        self.anti_hielo = datos_personaje["anti_hielo"]
        self.planeo = datos_personaje["planeo"]

    def update(self, tick, modo_propulsion=False, tiempo_parado=False, escudo_fenix=False):
        teclas = pygame.key.get_pressed()
        direccion = 0
        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            direccion -= 1
        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            direccion += 1

        self.dir_x = direccion

        if self.en_hielo and not self.anti_hielo:
            self.vel_x += direccion * 0.45
            self.vel_x *= 0.94
            self.vel_x = max(-self.vel_max * 1.2, min(self.vel_max * 1.2, self.vel_x))
        else:
            self.vel_x = direccion * self.vel_max

        self.rect.x += int(self.vel_x)

        if self.rect.right < 0:
            self.rect.left = ANCHO
        elif self.rect.left > ANCHO:
            self.rect.right = 0

        if not modo_propulsion:
            factor_tiempo = 0.35 if (tiempo_parado and self.vel_y > 0) else 1.0
            grav_actual = (GRAVEDAD * 0.68 if (self.planeo and self.vel_y > 0) else GRAVEDAD) * factor_tiempo
            self.vel_y += grav_actual
            self.rect.y += int(self.vel_y)

        dibujar_personaje_detallado(
            self.image,
            self.datos,
            tam=52,
            tick=tick,
            dir_x=self.dir_x,
            vel_y=self.vel_y,
            modo_propulsion=modo_propulsion,
            tiempo_parado=tiempo_parado,
            escudo_fenix=escudo_fenix,
        )


class Plataforma(pygame.sprite.Sprite):
    def __init__(self, x, y, tipo="normal", ancho=86):
        super().__init__()
        self.tipo = tipo
        self.ancho = ancho
        self.image = pygame.Surface((ancho, 22), pygame.SRCALPHA)
        self._dibujar_bloque()
        self.rect = self.image.get_rect(topleft=(x, y))
        self.dir_x = random.choice([-2.4, 2.4]) if tipo == "movil" else 0

    def convertir_a(self, nuevo_tipo):
        self.tipo = nuevo_tipo
        self.dir_x = random.choice([-2.4, 2.4]) if nuevo_tipo == "movil" else 0
        self.image.fill((0, 0, 0, 0))
        self._dibujar_bloque()

    def _dibujar_bloque(self):
        w = self.ancho
        if self.tipo == "normal":
            pygame.draw.rect(self.image, (115, 78, 48), (2, 7, w - 4, 13), border_radius=6)
            pygame.draw.rect(self.image, (65, 210, 105), (0, 3, w, 9), border_radius=5)
            pygame.draw.rect(self.image, (130, 245, 155), (4, 4, w - 8, 3), border_radius=2)
            pygame.draw.rect(self.image, (35, 130, 65), (0, 3, w, 17), width=2, border_radius=6)
        elif self.tipo == "movil":
            pygame.draw.rect(self.image, (45, 120, 210), (0, 4, w, 15), border_radius=7)
            pygame.draw.rect(self.image, (95, 185, 255), (3, 5, w - 6, 6), border_radius=4)
            pygame.draw.rect(self.image, (25, 70, 140), (0, 4, w, 15), width=2, border_radius=7)
            pygame.draw.circle(self.image, (255, 240, 100), (12, 11), 3)
            pygame.draw.circle(self.image, (255, 240, 100), (w - 12, 11), 3)
        elif self.tipo == "fragil":
            pygame.draw.rect(self.image, (175, 110, 60), (0, 4, w, 14), border_radius=4)
            pygame.draw.rect(self.image, (115, 68, 32), (0, 4, w, 14), width=2, border_radius=4)
            mid = w // 2
            pygame.draw.line(self.image, (75, 42, 18), (mid - 5, 4), (mid + 2, 11), 2)
            pygame.draw.line(self.image, (75, 42, 18), (mid + 2, 11), (mid - 3, 17), 2)
        elif self.tipo == "muelle":
            pygame.draw.rect(self.image, (235, 130, 35), (0, 8, w, 12), border_radius=6)
            pygame.draw.rect(self.image, (165, 80, 15), (0, 8, w, 12), width=2, border_radius=6)
            cx = w // 2
            pygame.draw.line(self.image, (210, 215, 225), (cx - 10, 8), (cx + 10, 5), 2)
            pygame.draw.rect(self.image, (255, 55, 65), (cx - 15, 0, 30, 4), border_radius=2)
        elif self.tipo == "hielo":
            pygame.draw.rect(self.image, (145, 235, 255), (0, 4, w, 14), border_radius=6)
            pygame.draw.rect(self.image, (225, 250, 255), (4, 5, w - 8, 5), border_radius=3)
            pygame.draw.rect(self.image, (85, 185, 220), (0, 4, w, 14), width=2, border_radius=6)

    def update(self, tiempo_parado=False):
        if self.tipo == "movil" and not tiempo_parado:
            self.rect.x += self.dir_x
            if self.rect.left <= 0 or self.rect.right >= ANCHO:
                self.dir_x *= -1


class Moneda(pygame.sprite.Sprite):
    def __init__(self, x, y, valor=1):
        super().__init__()
        self.base_y = float(y)
        self.pos_x = float(x)
        self.valor = valor
        self.fase = random.uniform(0, math.pi * 2)
        self.image = pygame.Surface((26, 26), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=(x, y))

    def update(self, jugador=None, agujero_blanco=False):
        self.fase += 0.1
        radio_efecto = 9999 if agujero_blanco else (jugador.radio_iman if jugador else 0)
        velocidad_atraccion = 12.5 if agujero_blanco else 6.8

        if jugador and radio_efecto > 0:
            dx = jugador.rect.centerx - self.pos_x
            dy = jugador.rect.centery - self.base_y
            dist = math.hypot(dx, dy)
            if 0 < dist < radio_efecto:
                self.pos_x += (dx / dist) * velocidad_atraccion
                self.base_y += (dy / dist) * velocidad_atraccion

        self.image.fill((0, 0, 0, 0))
        ancho_giro = max(6, int(abs(math.cos(self.fase)) * 20))
        x_izq = 13 - ancho_giro // 2

        if self.valor >= 5:
            # Gema cósmica romboidal
            pts = [(13, 2), (13 + ancho_giro // 2, 13), (13, 24), (13 - ancho_giro // 2, 13)]
            pygame.draw.polygon(self.image, (130, 60, 255), pts)
            pygame.draw.polygon(self.image, (110, 250, 255), pts, width=2)
        elif self.valor >= 3:
            # Moneda estelar rubí
            pygame.draw.ellipse(self.image, (180, 30, 70), (x_izq, 2, ancho_giro, 22))
            pygame.draw.ellipse(self.image, (255, 90, 140), (x_izq + 1, 3, max(3, ancho_giro - 2), 20))
            pygame.draw.ellipse(self.image, COLOR_ORO, (x_izq, 2, ancho_giro, 22), width=1)
        else:
            # Moneda solar dorada 3D
            pygame.draw.ellipse(self.image, (205, 145, 10), (x_izq, 2, ancho_giro, 22))
            pygame.draw.ellipse(self.image, COLOR_ORO, (x_izq + 1, 3, max(3, ancho_giro - 2), 20))

        self.rect.centerx = int(self.pos_x)
        self.rect.centery = int(self.base_y + math.sin(self.fase) * 4)


def elegir_tipo_bloque(altura):
    r = random.random()
    if altura < 300:
        if r < 0.68:
            return "normal"
        elif r < 0.85:
            return "muelle"
        else:
            return "movil"
    else:
        if r < 0.35:
            return "normal"
        elif r < 0.60:
            return "movil"
        elif r < 0.79:
            return "fragil"
        elif r < 0.91:
            return "hielo"
        else:
            return "muelle"


def elegir_valor_moneda(altura):
    r = random.random()
    if altura >= 3000 and r < 0.25:
        return 5
    elif altura >= 900 and r < 0.35:
        return 3
    return 1


def obtener_datos_personaje(pid):
    for p in CATALOGO_PERSONAJES:
        if p["id"] == pid:
            return p
    return CATALOGO_PERSONAJES[0]


def crear_estado_inicial(pid_equipado):
    datos = obtener_datos_personaje(pid_equipado)
    jugador = Jugador(datos)
    plataformas = pygame.sprite.Group()
    monedas = pygame.sprite.Group()

    base = Plataforma(ANCHO // 2 - 58, ALTO - 42, tipo="normal", ancho=116)
    plataformas.add(base)

    for i in range(1, 8):
        x = random.randint(20, ANCHO - 110)
        y = ALTO - 42 - (i * 98)
        tipo = elegir_tipo_bloque(0)
        plat = Plataforma(x, y, tipo=tipo)
        plataformas.add(plat)
        if tipo != "fragil" and random.random() < 0.42:
            monedas.add(Moneda(plat.rect.centerx, plat.rect.top - 18, valor=1))

    return jugador, plataformas, monedas, 0, 0, False


def dibujar_menu_principal(pantalla, progreso, indice_sel, mensaje_tienda, fuentes, tick):
    fuente, fuente_peq, fuente_grande = fuentes
    pantalla.fill((16, 20, 36))

    for i in range(24):
        x = (i * 79) % ANCHO
        y = (i * 123 + tick // 2) % ALTO
        pygame.draw.circle(pantalla, (34, 44, 75), (x, y), 2)

    titulo = fuente_grande.render("SUBIDA INFINITA", True, COLOR_ORO)
    pantalla.blit(titulo, titulo.get_rect(center=(ANCHO // 2, 32)))

    t_rec = fuente_peq.render(f"Récord Histórico: {progreso.get('record_altura', 0)} m", True, COLOR_CIAN)
    pantalla.blit(t_rec, t_rec.get_rect(center=(ANCHO // 2, 56)))

    caja_oro = pygame.Rect(32, 74, 255, 34)
    pygame.draw.rect(pantalla, (34, 40, 65), caja_oro, border_radius=17)
    pygame.draw.rect(pantalla, COLOR_ORO, caja_oro, width=2, border_radius=17)
    t_saldo = fuente.render(f"Monedas: {progreso['monedas']}", True, COLOR_ORO)
    pantalla.blit(t_saldo, t_saldo.get_rect(center=caja_oro.center))

    caja_shop = pygame.Rect(302, 74, 245, 34)
    pygame.draw.rect(pantalla, (45, 95, 165), caja_shop, border_radius=17)
    pygame.draw.rect(pantalla, COLOR_CIAN, caja_shop, width=2, border_radius=17)
    t_shop = fuente_peq.render("[T] COMPRAR MONEDAS", True, (255, 255, 255))
    pantalla.blit(t_shop, t_shop.get_rect(center=caja_shop.center))

    personaje = CATALOGO_PERSONAJES[indice_sel]
    es_desbloqueado = personaje["id"] in progreso["desbloqueados"]
    es_equipado = personaje["id"] == progreso["equipado"]

    tarjeta = pygame.Rect(42, 120, ANCHO - 84, 305)
    pygame.draw.rect(pantalla, (28, 34, 58), tarjeta, border_radius=18)
    borde_color = COLOR_VERDE if es_equipado else (personaje["color"] if es_desbloqueado else COLOR_ROJO)
    pygame.draw.rect(pantalla, borde_color, tarjeta, width=3, border_radius=18)

    pantalla.blit(fuente_grande.render("<", True, COLOR_TEXTO), (12, 255))
    pantalla.blit(fuente_grande.render(">", True, COLOR_TEXTO), (ANCHO - 32, 255))

    estado_txt = "DESBLOQUEADO" if es_desbloqueado else "BLOQUEADO"
    color_estado = COLOR_VERDE if es_desbloqueado else COLOR_ROJO
    t_idx = fuente_peq.render(
        f"{indice_sel + 1}/{len(CATALOGO_PERSONAJES)} • {personaje['rareza']} • {estado_txt}",
        True,
        color_estado,
    )
    pantalla.blit(t_idx, t_idx.get_rect(center=(ANCHO // 2, 138)))

    pygame.draw.ellipse(pantalla, (45, 55, 90), (ANCHO // 2 - 46, 224, 92, 18))
    avatar_surf = pygame.Surface((88, 88), pygame.SRCALPHA)
    dibujar_personaje_detallado(avatar_surf, personaje, tam=88, tick=tick, vel_y=-3)
    if not es_desbloqueado:
        avatar_surf.set_alpha(145)
    pantalla.blit(avatar_surf, avatar_surf.get_rect(center=(ANCHO // 2, 194)))

    t_nom = fuente.render(personaje["nombre"], True, personaje["color"])
    t_desc = fuente_peq.render(personaje["desc"], True, COLOR_TEXTO)
    t_hab = fuente_peq.render(f"Habilidad: {personaje['habilidad_txt']}", True, COLOR_TIEMPO)
    pantalla.blit(t_nom, t_nom.get_rect(center=(ANCHO // 2, 254)))
    pantalla.blit(t_desc, t_desc.get_rect(center=(ANCHO // 2, 276)))
    pantalla.blit(t_hab, t_hab.get_rect(center=(ANCHO // 2, 298)))

    salto_pct = int((personaje["salto"] - 0.85) * 145)
    vel_pct = int((personaje["velocidad"] - 0.85) * 135)

    pantalla.blit(fuente_peq.render("Salto:", True, COLOR_TEXTO), (85, 322))
    pygame.draw.rect(pantalla, (48, 54, 80), (180, 326, 210, 10), border_radius=5)
    pygame.draw.rect(pantalla, COLOR_VERDE, (180, 326, min(210, salto_pct * 2), 10), border_radius=5)

    pantalla.blit(fuente_peq.render("Velocidad:", True, COLOR_TEXTO), (85, 342))
    pygame.draw.rect(pantalla, (48, 54, 80), (180, 346, 210, 10), border_radius=5)
    pygame.draw.rect(pantalla, (80, 185, 255), (180, 346, min(210, vel_pct * 2), 10), border_radius=5)

    boton = pygame.Rect(95, 372, ANCHO - 190, 38)
    if es_equipado:
        pygame.draw.rect(pantalla, (40, 135, 78), boton, border_radius=12)
        t_btn = fuente.render("EQUIPADO", True, (255, 255, 255))
    elif es_desbloqueado:
        pygame.draw.rect(pantalla, (55, 110, 195), boton, border_radius=12)
        t_btn = fuente.render("[ENTER] EQUIPAR", True, (255, 255, 255))
    else:
        puede_comprar = progreso["monedas"] >= personaje["precio"]
        color_btn = (185, 135, 20) if puede_comprar else (70, 72, 88)
        pygame.draw.rect(pantalla, color_btn, boton, border_radius=12)
        t_btn = fuente.render(f"[ENTER] COMPRAR ({personaje['precio']})", True, (255, 255, 255))
    pantalla.blit(t_btn, t_btn.get_rect(center=boton.center))

    # Rejilla de 4 filas x 6 columnas para los 24 personajes
    for i, p in enumerate(CATALOGO_PERSONAJES):
        fila = i // 6
        col = i % 6
        rect_m = pygame.Rect(58 + col * 79, 438 + fila * 46, 66, 40)
        desb = p["id"] in progreso["desbloqueados"]
        eq = p["id"] == progreso["equipado"]
        pygame.draw.rect(pantalla, (34, 40, 66), rect_m, border_radius=8)
        if i == indice_sel:
            pygame.draw.rect(pantalla, (255, 255, 255), rect_m, width=2, border_radius=8)
        elif eq:
            pygame.draw.rect(pantalla, COLOR_VERDE, rect_m, width=2, border_radius=8)
        elif not desb:
            pygame.draw.rect(pantalla, (90, 50, 60), rect_m, width=1, border_radius=8)

        mini_surf = pygame.Surface((32, 32), pygame.SRCALPHA)
        dibujar_personaje_detallado(mini_surf, p, tam=32, tick=tick)
        if not desb:
            mini_surf.set_alpha(85)
        pantalla.blit(mini_surf, (rect_m.x + 17, rect_m.y + 4))

    if mensaje_tienda:
        t_msg = fuente_peq.render(mensaje_tienda, True, COLOR_ORO)
        pantalla.blit(t_msg, t_msg.get_rect(center=(ANCHO // 2, 642)))

    caja_start = pygame.Rect(55, 666, ANCHO - 110, 54)
    pygame.draw.rect(pantalla, (48, 175, 92), caja_start, border_radius=14)
    pygame.draw.rect(pantalla, (165, 255, 195), caja_start, width=2, border_radius=14)
    t_start = fuente.render("PULSA [ESPACIO] PARA JUGAR", True, (255, 255, 255))
    pantalla.blit(t_start, t_start.get_rect(center=caja_start.center))

    t_controles = fuente_peq.render("Flechas: Navegar 24 héroes | ENTER: Comprar/Equipar | T: Tienda", True, COLOR_GRIS)
    pantalla.blit(t_controles, t_controles.get_rect(center=(ANCHO // 2, ALTO - 28)))


def dibujar_tienda_monedas(pantalla, progreso, indice_pack, confirmando_compra, mensaje_tienda, fuentes):
    fuente, fuente_peq, fuente_grande = fuentes
    pantalla.fill((14, 18, 32))

    titulo = fuente_grande.render("TIENDA DE MONEDAS", True, COLOR_ORO)
    sub = fuente_peq.render("Consigue monedas para desbloquear titanes y dioses", True, COLOR_GRIS)
    pantalla.blit(titulo, titulo.get_rect(center=(ANCHO // 2, 50)))
    pantalla.blit(sub, sub.get_rect(center=(ANCHO // 2, 84)))

    t_saldo = fuente.render(f"Saldo actual: {progreso['monedas']} monedas", True, COLOR_VERDE)
    pantalla.blit(t_saldo, t_saldo.get_rect(center=(ANCHO // 2, 122)))

    for i, pack in enumerate(PAQUETES_MONEDAS):
        caja = pygame.Rect(48, 155 + i * 112, ANCHO - 96, 94)
        seleccionado = (i == indice_pack)
        pygame.draw.rect(pantalla, (32, 40, 68) if seleccionado else (24, 28, 48), caja, border_radius=14)
        pygame.draw.rect(pantalla, COLOR_ORO if seleccionado else (65, 75, 110), caja, width=3 if seleccionado else 1, border_radius=14)

        pygame.draw.circle(pantalla, COLOR_ORO, (caja.x + 42, caja.centery), 22)
        pygame.draw.circle(pantalla, (255, 245, 165), (caja.x + 42, caja.centery), 15, 2)

        t_nom = fuente.render(f"{pack['nombre']} (+{pack['monedas']})", True, COLOR_TEXTO)
        t_bon = fuente_peq.render(pack["bonus"], True, COLOR_CIAN)
        t_pre = fuente.render(pack["precio_eur"], True, COLOR_ORO)

        pantalla.blit(t_nom, (caja.x + 80, caja.y + 18))
        pantalla.blit(t_bon, (caja.x + 80, caja.y + 52))
        pantalla.blit(t_pre, t_pre.get_rect(midright=(caja.right - 20, caja.centery)))

    if mensaje_tienda:
        t_msg = fuente_peq.render(mensaje_tienda, True, COLOR_VERDE)
        pantalla.blit(t_msg, t_msg.get_rect(center=(ANCHO // 2, 625)))

    t_ayuda = fuente_peq.render("ARRIBA/ABAJO: Elegir paquete  |  ENTER: Comprar  |  ESC: Volver", True, COLOR_GRIS)
    pantalla.blit(t_ayuda, t_ayuda.get_rect(center=(ANCHO // 2, ALTO - 38)))

    if confirmando_compra:
        overlay = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 195))
        pantalla.blit(overlay, (0, 0))

        modal = pygame.Rect(55, ALTO // 2 - 115, ANCHO - 110, 230)
        pygame.draw.rect(pantalla, (28, 35, 60), modal, border_radius=18)
        pygame.draw.rect(pantalla, COLOR_ORO, modal, width=3, border_radius=18)

        pack = PAQUETES_MONEDAS[indice_pack]
        t1 = fuente.render("CONFIRMAR COMPRA", True, COLOR_ORO)
        t2 = fuente_peq.render(f"Producto: {pack['nombre']} (+{pack['monedas']} monedas)", True, COLOR_TEXTO)
        t3 = fuente_peq.render(f"Importe: {pack['precio_eur']} (Simulación de tienda)", True, COLOR_CIAN)
        t4 = fuente.render("[S] Confirmar pago", True, COLOR_VERDE)
        t5 = fuente.render("[N] Cancelar", True, COLOR_ROJO)

        pantalla.blit(t1, t1.get_rect(center=(ANCHO // 2, modal.y + 34)))
        pantalla.blit(t2, t2.get_rect(center=(ANCHO // 2, modal.y + 78)))
        pantalla.blit(t3, t3.get_rect(center=(ANCHO // 2, modal.y + 106)))
        pantalla.blit(t4, t4.get_rect(center=(ANCHO // 2, modal.y + 154)))
        pantalla.blit(t5, t5.get_rect(center=(ANCHO // 2, modal.y + 190)))


def main():
    pygame.init()
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Subida Infinita - Colección Suprema")
    reloj = pygame.time.Clock()

    fuente = pygame.font.SysFont("consolas", 19, bold=True)
    fuente_peq = pygame.font.SysFont("consolas", 14)
    fuente_grande = pygame.font.SysFont("consolas", 32, bold=True)
    fuentes = (fuente, fuente_peq, fuente_grande)

    sonido = GestorSonido()
    progreso = cargar_progreso()
    fondo = FondoGalaxiasYBiomas()

    estado_pantalla = "menu"
    indice_sel = 0
    indice_pack = 0
    confirmando_compra = False
    mensaje_tienda = ""
    timer_mensaje = 0

    jugador, plataformas, monedas, altura, monedas_partida, game_over = crear_estado_inicial(progreso["equipado"])
    particulas = []
    buffer_truco = ""

    frames_propulsion_admin = 0
    frames_mensaje_admin = 0
    frames_tiempo_parado = 0
    frames_agujero_blanco = 0
    frames_escudo_fenix = 0
    cooldown_habilidad = 0
    bioma_anterior = fondo.obtener_nombre_bioma(0)
    frames_aviso_bioma = 0
    tick = 0

    while True:
        reloj.tick(FPS)
        tick += 1

        if timer_mensaje > 0:
            timer_mensaje -= 1
            if timer_mensaje == 0:
                mensaje_tienda = ""

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                guardar_progreso(progreso)
                pygame.quit()
                sys.exit()

            if evento.type == pygame.KEYDOWN:
                if estado_pantalla == "menu":
                    if evento.key in (pygame.K_LEFT, pygame.K_a):
                        indice_sel = (indice_sel - 1) % len(CATALOGO_PERSONAJES)
                    elif evento.key in (pygame.K_RIGHT, pygame.K_d):
                        indice_sel = (indice_sel + 1) % len(CATALOGO_PERSONAJES)
                    elif evento.key in (pygame.K_UP, pygame.K_w):
                        indice_sel = (indice_sel - 6) % len(CATALOGO_PERSONAJES)
                    elif evento.key in (pygame.K_DOWN, pygame.K_s):
                        indice_sel = (indice_sel + 6) % len(CATALOGO_PERSONAJES)
                    elif evento.key == pygame.K_t:
                        estado_pantalla = "tienda_monedas"
                        confirmando_compra = False
                        mensaje_tienda = ""
                    elif evento.key in (pygame.K_RETURN, pygame.K_b):
                        pers = CATALOGO_PERSONAJES[indice_sel]
                        pid = pers["id"]
                        if pid in progreso["desbloqueados"]:
                            progreso["equipado"] = pid
                            guardar_progreso(progreso)
                            sonido.tocar("salto")
                            mensaje_tienda = f"Has equipado a {pers['nombre']}."
                            timer_mensaje = 120
                        else:
                            if progreso["monedas"] >= pers["precio"]:
                                progreso["monedas"] -= pers["precio"]
                                progreso["desbloqueados"].append(pid)
                                progreso["equipado"] = pid
                                guardar_progreso(progreso)
                                sonido.tocar("compra")
                                mensaje_tienda = f"¡Desbloqueado y equipado: {pers['nombre']}!"
                                timer_mensaje = 150
                            else:
                                faltan = pers["precio"] - progreso["monedas"]
                                mensaje_tienda = f"Te faltan {faltan} monedas. Pulsa [T] para conseguir más."
                                timer_mensaje = 160
                    elif evento.key == pygame.K_SPACE:
                        jugador, plataformas, monedas, altura, monedas_partida, game_over = crear_estado_inicial(
                            progreso["equipado"]
                        )
                        particulas.clear()
                        buffer_truco = ""
                        frames_propulsion_admin = 0
                        frames_tiempo_parado = 0
                        frames_agujero_blanco = 0
                        frames_escudo_fenix = 0
                        cooldown_habilidad = 0
                        bioma_anterior = fondo.obtener_nombre_bioma(0)
                        frames_aviso_bioma = 0
                        estado_pantalla = "jugando"

                elif estado_pantalla == "tienda_monedas":
                    if confirmando_compra:
                        if evento.key == pygame.K_s:
                            pack = PAQUETES_MONEDAS[indice_pack]
                            progreso["monedas"] += pack["monedas"]
                            guardar_progreso(progreso)
                            sonido.tocar("compra")
                            confirmando_compra = False
                            mensaje_tienda = f"¡Compra completada! +{pack['monedas']} monedas añadidas."
                            timer_mensaje = 160
                        elif evento.key in (pygame.K_n, pygame.K_ESCAPE):
                            confirmando_compra = False
                    else:
                        if evento.key in (pygame.K_UP, pygame.K_w):
                            indice_pack = (indice_pack - 1) % len(PAQUETES_MONEDAS)
                        elif evento.key in (pygame.K_DOWN, pygame.K_s):
                            indice_pack = (indice_pack + 1) % len(PAQUETES_MONEDAS)
                        elif evento.key == pygame.K_RETURN:
                            confirmando_compra = True
                        elif evento.key in (pygame.K_ESCAPE, pygame.K_m):
                            estado_pantalla = "menu"
                            mensaje_tienda = ""

                elif estado_pantalla == "jugando":
                    if game_over:
                        if evento.key == pygame.K_SPACE:
                            jugador, plataformas, monedas, altura, monedas_partida, game_over = crear_estado_inicial(
                                progreso["equipado"]
                            )
                            particulas.clear()
                            buffer_truco = ""
                            frames_propulsion_admin = 0
                            frames_tiempo_parado = 0
                            frames_agujero_blanco = 0
                            frames_escudo_fenix = 0
                            cooldown_habilidad = 0
                            bioma_anterior = fondo.obtener_nombre_bioma(0)
                            frames_aviso_bioma = 0
                        elif evento.key == pygame.K_m:
                            estado_pantalla = "menu"
                    else:
                        if evento.key in (pygame.K_e, pygame.K_LSHIFT, pygame.K_RSHIFT):
                            hab = jugador.datos["habilidad"]
                            if hab and cooldown_habilidad == 0:
                                cooldown_habilidad = jugador.datos["cooldown"]

                                if hab == "tiempo":
                                    frames_tiempo_parado = 210
                                    sonido.tocar("tiempo")
                                elif hab == "impulso":
                                    jugador.vel_y = jugador.fuerza_salto * 1.48
                                    sonido.tocar("habilidad")
                                elif hab == "plataforma":
                                    plat_inv = Plataforma(jugador.rect.centerx - 48, jugador.rect.bottom + 10, tipo="normal", ancho=96)
                                    plataformas.add(plat_inv)
                                    jugador.vel_y = jugador.fuerza_salto
                                    sonido.tocar("habilidad")
                                elif hab == "teleport":
                                    jugador.rect.y = max(80, jugador.rect.y - 230)
                                    jugador.vel_y = jugador.fuerza_salto * 0.9
                                    sonido.tocar("habilidad")
                                elif hab == "mega_teleport":
                                    jugador.rect.y = max(60, jugador.rect.y - 340)
                                    jugador.vel_y = jugador.fuerza_salto * 1.15
                                    frames_escudo_fenix = max(frames_escudo_fenix, 360)
                                    sonido.tocar("habilidad")
                                elif hab == "lluvia":
                                    sonido.tocar("moneda")
                                    for plat in plataformas:
                                        if plat.rect.top < jugador.rect.bottom:
                                            monedas.add(Moneda(plat.rect.centerx, plat.rect.top - 20, valor=3))
                                elif hab == "tiempo_impulso":
                                    frames_tiempo_parado = 210
                                    jugador.vel_y = jugador.fuerza_salto * 1.48
                                    sonido.tocar("tiempo")
                                elif hab == "tiempo_lluvia":
                                    frames_tiempo_parado = 240
                                    sonido.tocar("tiempo")
                                    for plat in plataformas:
                                        monedas.add(Moneda(plat.rect.centerx, plat.rect.top - 20, valor=5))
                                elif hab == "agujero_blanco":
                                    frames_agujero_blanco = 240
                                    jugador.vel_y = min(jugador.vel_y, jugador.fuerza_salto * 1.25)
                                    sonido.tocar("habilidad")
                                elif hab == "onda_sismica":
                                    sonido.tocar("sismo")
                                    jugador.vel_y = jugador.fuerza_salto * 1.35
                                    for plat in plataformas:
                                        if plat.tipo in ("fragil", "hielo"):
                                            plat.convertir_a("normal")
                                elif hab == "escudo_fenix":
                                    frames_escudo_fenix = 720
                                    sonido.tocar("habilidad")
                                    for plat in plataformas:
                                        if random.random() < 0.5:
                                            monedas.add(Moneda(plat.rect.centerx, plat.rect.top - 20, valor=3))
                                elif hab == "muelles":
                                    sonido.tocar("muelle")
                                    for plat in plataformas:
                                        plat.convertir_a("muelle")
                                elif hab == "onda_agujero":
                                    frames_agujero_blanco = 240
                                    jugador.vel_y = jugador.fuerza_salto * 1.4
                                    sonido.tocar("sismo")
                                    for plat in plataformas:
                                        plat.convertir_a("normal")
                                elif hab == "omnipotencia":
                                    frames_tiempo_parado = 270
                                    frames_agujero_blanco = 270
                                    frames_escudo_fenix = 720
                                    jugador.vel_y = jugador.fuerza_salto * 1.75
                                    sonido.tocar("tiempo")
                                    for plat in plataformas:
                                        plat.convertir_a("muelle")
                                        monedas.add(Moneda(plat.rect.centerx, plat.rect.top - 22, valor=5))

                                for _ in range(24):
                                    particulas.append(
                                        Particula(
                                            jugador.rect.centerx,
                                            jugador.rect.centery,
                                            random.choice([COLOR_ORO, COLOR_CIAN, COLOR_ADMIN, COLOR_VERDE]),
                                            vida=34,
                                            radio=5,
                                        )
                                    )

                        if evento.unicode.isalpha():
                            buffer_truco = (buffer_truco + evento.unicode.lower())[-5:]
                            if buffer_truco == "admin" and frames_propulsion_admin == 0:
                                frames_propulsion_admin = 40
                                frames_mensaje_admin = 95
                                monedas_partida += 100
                                sonido.tocar("habilidad")
                                buffer_truco = ""

        if estado_pantalla == "menu":
            dibujar_menu_principal(pantalla, progreso, indice_sel, mensaje_tienda, fuentes, tick)
            pygame.display.flip()
            continue

        if estado_pantalla == "tienda_monedas":
            dibujar_tienda_monedas(pantalla, progreso, indice_pack, confirmando_compra, mensaje_tienda, fuentes)
            pygame.display.flip()
            continue

        # --- LÓGICA DE PARTIDA ---
        offset_camara_x = 0
        if not game_over:
            if cooldown_habilidad > 0:
                cooldown_habilidad -= 1
            if frames_tiempo_parado > 0:
                frames_tiempo_parado -= 1
            if frames_agujero_blanco > 0:
                frames_agujero_blanco -= 1
            if frames_escudo_fenix > 0:
                frames_escudo_fenix -= 1

            tiempo_parado = frames_tiempo_parado > 0
            en_propulsion = frames_propulsion_admin > 0
            agujero_blanco = frames_agujero_blanco > 0
            escudo_fenix = frames_escudo_fenix > 0

            jugador.update(tick, modo_propulsion=en_propulsion, tiempo_parado=tiempo_parado, escudo_fenix=escudo_fenix)
            plataformas.update(tiempo_parado=tiempo_parado)
            monedas.update(jugador, agujero_blanco=agujero_blanco)

            if en_propulsion:
                frames_propulsion_admin -= 1
                subida_frame_px = 5
                altura = int(altura + 2.5)
                jugador.vel_y = -16
                jugador.rect.centery = ALTO // 2
                offset_camara_x = random.randint(-4, 4)
                fondo.desplazar_paralaje(subida_frame_px * 2)

                for _ in range(4):
                    c_prop = random.choice([COLOR_ADMIN, COLOR_CIAN, COLOR_ORO, (255, 110, 40)])
                    particulas.append(
                        Particula(
                            jugador.rect.centerx + random.randint(-12, 12),
                            jugador.rect.bottom,
                            c_prop,
                            vel_x=random.uniform(-1.5, 1.5),
                            vel_y=random.uniform(4.0, 9.0),
                            vida=22,
                            radio=5,
                        )
                    )

                for plat in plataformas:
                    plat.rect.y += subida_frame_px * 2
                    if plat.rect.top > ALTO:
                        plat.kill()

                for mon in monedas:
                    mon.base_y += subida_frame_px * 2
                    mon.rect.y += subida_frame_px * 2
                    if mon.rect.top > ALTO:
                        mon.kill()

                if frames_propulsion_admin == 0:
                    jugador.vel_y = jugador.fuerza_salto
                    plat_segura = Plataforma(jugador.rect.centerx - 48, jugador.rect.bottom + 8, tipo="normal", ancho=96)
                    plataformas.add(plat_segura)

            else:
                if jugador.datos["precio"] >= 800 and tick % 3 == 0:
                    particulas.append(Particula(jugador.rect.centerx, jugador.rect.bottom - 6, jugador.datos["visor"], vida=16, radio=3))

                if jugador.vel_y > 0:
                    colisiones = pygame.sprite.spritecollide(jugador, plataformas, False)
                    for plat in colisiones:
                        if jugador.rect.bottom <= plat.rect.bottom + 12:
                            jugador.rect.bottom = plat.rect.top + 3
                            jugador.en_hielo = (plat.tipo == "hielo")

                            if plat.tipo == "muelle":
                                jugador.vel_y = jugador.fuerza_salto * 1.65
                                sonido.tocar("muelle")
                                for _ in range(12):
                                    particulas.append(Particula(jugador.rect.centerx, plat.rect.top, (255, 140, 40), vida=22, radio=4))
                            elif plat.tipo == "fragil":
                                jugador.vel_y = jugador.fuerza_salto * 0.95
                                sonido.tocar("romper")
                                for _ in range(16):
                                    particulas.append(
                                        Particula(
                                            plat.rect.centerx + random.randint(-30, 30),
                                            plat.rect.centery,
                                            random.choice([(175, 110, 60), (125, 75, 35), (210, 150, 90)]),
                                            vel_x=random.uniform(-4.0, 4.0),
                                            vel_y=random.uniform(-2.5, 3.5),
                                            vida=28,
                                            radio=5,
                                        )
                                    )
                                plat.kill()
                            else:
                                jugador.vel_y = jugador.fuerza_salto
                                sonido.tocar("hielo" if plat.tipo == "hielo" else "salto")
                                c_polvo = (180, 240, 255) if plat.tipo == "hielo" else (220, 230, 240)
                                for _ in range(6):
                                    particulas.append(Particula(jugador.rect.centerx, plat.rect.top, c_polvo, vida=15, radio=3))
                            break

                if jugador.rect.top <= ALTO // 3:
                    desplazamiento = (ALTO // 3) - jugador.rect.top
                    jugador.rect.top = ALTO // 3
                    altura += desplazamiento // 2
                    fondo.desplazar_paralaje(desplazamiento)

                    for plat in plataformas:
                        plat.rect.y += desplazamiento
                        if plat.rect.top > ALTO:
                            plat.kill()

                    for mon in monedas:
                        mon.base_y += desplazamiento
                        mon.rect.y += desplazamiento
                        if mon.rect.top > ALTO:
                            mon.kill()

                    for part in particulas:
                        part.y += desplazamiento

            bioma_actual = fondo.obtener_nombre_bioma(altura)
            if bioma_actual != bioma_anterior:
                bioma_anterior = bioma_actual
                frames_aviso_bioma = 130

            recogidas = pygame.sprite.spritecollide(jugador, monedas, True)
            if recogidas:
                ganancia = sum(m.valor for m in recogidas)
                monedas_partida += ganancia
                sonido.tocar("moneda")
                for m in recogidas:
                    for _ in range(8):
                        particulas.append(Particula(m.rect.centerx, m.rect.centery, COLOR_ORO, vida=20, radio=4))

            while len(plataformas) < 8:
                plat_mas_alta = min(p.rect.y for p in plataformas) if plataformas else ALTO // 2
                nuevo_x = random.randint(20, ANCHO - 110)
                nuevo_y = plat_mas_alta - random.randint(85, 118)
                tipo = elegir_tipo_bloque(altura)
                nueva_plat = Plataforma(nuevo_x, nuevo_y, tipo=tipo)
                plataformas.add(nueva_plat)

                if tipo != "fragil" and random.random() < 0.42:
                    monedas.add(Moneda(nueva_plat.rect.centerx, nueva_plat.rect.top - 18, valor=elegir_valor_moneda(altura)))

            # Rescate automático si el Escudo Fénix está activo
            if jugador.rect.top > ALTO and not en_propulsion:
                if frames_escudo_fenix > 0:
                    frames_escudo_fenix = 0
                    jugador.rect.bottom = ALTO - 40
                    jugador.vel_y = jugador.fuerza_salto * 1.75
                    sonido.tocar("habilidad")
                    plat_rescate = Plataforma(jugador.rect.centerx - 55, ALTO - 35, tipo="normal", ancho=110)
                    plataformas.add(plat_rescate)
                    for _ in range(25):
                        particulas.append(Particula(jugador.rect.centerx, jugador.rect.centery, (255, 160, 40), vida=32, radio=5))
                else:
                    game_over = True
                    progreso["monedas"] += monedas_partida
                    if altura > progreso.get("record_altura", 0):
                        progreso["record_altura"] = altura
                    guardar_progreso(progreso)

        for p in particulas[:]:
            p.update()
            if p.vida <= 0:
                particulas.remove(p)

        fondo.actualizar_y_dibujar(pantalla, altura, tick, tiempo_parado=(frames_tiempo_parado > 0))
        for plat in plataformas:
            pantalla.blit(plat.image, (plat.rect.x + offset_camara_x, plat.rect.y))
        for mon in monedas:
            pantalla.blit(mon.image, (mon.rect.x + offset_camara_x, mon.rect.y))
        for p in particulas:
            p.draw(pantalla)
        pantalla.blit(jugador.image, (jugador.rect.x + offset_camara_x, jugador.rect.y))

        # HUD Superior
        hud_surf = pygame.Surface((ANCHO - 20, 74), pygame.SRCALPHA)
        pygame.draw.rect(hud_surf, (15, 20, 35, 175), (0, 0, ANCHO - 20, 74), border_radius=12)
        pantalla.blit(hud_surf, (10, 8))

        puntuacion_total = altura + (monedas_partida * 10)
        nombre_bioma = fondo.obtener_nombre_bioma(altura)
        t_puntos = fuente.render(f"Puntos: {puntuacion_total}  |  {nombre_bioma}", True, COLOR_TEXTO)
        t_detalle = fuente_peq.render(
            f"Altura: {altura}m (Récord: {progreso.get('record_altura', 0)}m)  |  Monedas: +{monedas_partida}",
            True,
            COLOR_ORO,
        )
        pantalla.blit(t_puntos, (22, 13))
        pantalla.blit(t_detalle, (22, 38))

        if jugador.datos["habilidad"]:
            if cooldown_habilidad == 0:
                t_hab_hud = fuente_peq.render(f"HABILIDAD LISTA: {jugador.datos['habilidad_txt']}", True, COLOR_VERDE)
            else:
                segs = round(cooldown_habilidad / FPS, 1)
                t_hab_hud = fuente_peq.render(f"Recargando habilidad: {segs}s...", True, COLOR_GRIS)
            pantalla.blit(t_hab_hud, (22, 59))

        y_banner = 102
        if frames_aviso_bioma > 0:
            frames_aviso_bioma -= 1
            t_bio = fuente.render(f"ZONA ALCANZADA: {nombre_bioma.upper()}", True, COLOR_CIAN)
            pantalla.blit(t_bio, t_bio.get_rect(center=(ANCHO // 2, y_banner)))
            y_banner += 26

        if frames_tiempo_parado > 0:
            t_tp = fuente.render(f"TIEMPO DETENIDO ({round(frames_tiempo_parado / FPS, 1)}s)", True, COLOR_TIEMPO)
            pantalla.blit(t_tp, t_tp.get_rect(center=(ANCHO // 2, y_banner)))
            y_banner += 26

        if frames_agujero_blanco > 0:
            t_ab = fuente.render(f"AGUJERO BLANCO ACTIVO ({round(frames_agujero_blanco / FPS, 1)}s)", True, COLOR_DIVINO)
            pantalla.blit(t_ab, t_ab.get_rect(center=(ANCHO // 2, y_banner)))
            y_banner += 26

        if frames_escudo_fenix > 0:
            t_ef = fuente.render(f"ESCUDO FÉNIX ACTIVO ({round(frames_escudo_fenix / FPS, 1)}s)", True, COLOR_MITICO)
            pantalla.blit(t_ef, t_ef.get_rect(center=(ANCHO // 2, y_banner)))
            y_banner += 26

        if frames_mensaje_admin > 0:
            frames_mensaje_admin -= 1
            aviso = fuente.render("¡HIPER-PROPULSIÓN ADMIN: +100m!", True, COLOR_ADMIN)
            pantalla.blit(aviso, aviso.get_rect(center=(ANCHO // 2, y_banner)))

        if game_over:
            overlay = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 175))
            pantalla.blit(overlay, (0, 0))

            t1 = fuente_grande.render("FIN DEL JUEGO", True, COLOR_ROJO)
            t2 = fuente.render(f"Puntuación Total: {puntuacion_total}", True, COLOR_ORO)
            t3 = fuente_peq.render(
                f"Altura: {altura}m (Récord: {progreso.get('record_altura', 0)}m) | Banco: {progreso['monedas']}",
                True,
                COLOR_TEXTO,
            )
            t4 = fuente.render("ESPACIO: Jugar de nuevo", True, COLOR_VERDE)
            t5 = fuente.render("M: Ir a Colección (24 Héroes)", True, COLOR_CIAN)

            pantalla.blit(t1, t1.get_rect(center=(ANCHO // 2, ALTO // 2 - 75)))
            pantalla.blit(t2, t2.get_rect(center=(ANCHO // 2, ALTO // 2 - 25)))
            pantalla.blit(t3, t3.get_rect(center=(ANCHO // 2, ALTO // 2 + 10)))
            pantalla.blit(t4, t4.get_rect(center=(ANCHO // 2, ALTO // 2 + 65)))
            pantalla.blit(t5, t5.get_rect(center=(ANCHO // 2, ALTO // 2 + 105)))

        pygame.display.flip()


if __name__ == "__main__":
    main()
