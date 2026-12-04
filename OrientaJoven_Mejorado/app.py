import os
import re
import random
import hashlib
import hmac
import streamlit as st
import mysql.connector
from mysql.connector import Error
from conexion import crear_tabla

st.set_page_config(page_title="OrientaJoven", page_icon="🎓", layout="wide", initial_sidebar_state="collapsed")

# Crear tabla de usuarios
crear_tabla()

# ===================== DATOS =====================
CARRERAS = {
    "Ingeniería de Sistemas": {
        "areas": ["Tecnología", "Matemáticas"], 
        "descripcion": "Desarrollo de software, bases de datos, ciberseguridad y análisis de datos.", 
        "sueldo_promedio": "S/ 3,500 - S/ 6,500", 
        "ventajas": ["Alta demanda laboral a nivel global y posibilidad de trabajar remotamente.", "Salarios competitivos y rápida inserción al mercado laboral.", "Constante innovación: nunca te aburrirás de aprender cosas nuevas."], 
        "retos": ["Requiere aprendizaje continuo (si no te actualizas, quedas obsoleto).", "Puede generar mucho estrés por plazos de entrega ajustados (burnout).", "Muchas horas frente a la pantalla, lo que exige disciplina para cuidar la salud."], 
        "universidades": ["UNP", "UDEP", "UCV", "UTP"],
        "imagen": "https://images.unsplash.com/photo-1517694712202-14dd9538aa97?auto=format&fit=crop&w=600&q=80",
        "color": "#e0f2fe"
    },
    "Ingeniería Industrial": {
        "areas": ["Matemáticas", "Negocios"], 
        "descripcion": "Optimización de procesos, logística, gestión de la cadena de suministro y productividad.", 
        "sueldo_promedio": "S/ 3,200 - S/ 5,800", 
        "ventajas": ["Es una carrera muy versátil: puedes trabajar en minería, retail, salud o banca.", "Te enseña a ver el panorama completo de una empresa, ideal para gerenciar.", "Alta empleabilidad en fábricas y grandes corporaciones."], 
        "retos": ["Exige un alto dominio de matemáticas avanzadas y estadística.", "A menudo implica trabajar directamente en plantas o almacenes (no todo es oficina).", "Manejo constante de presión por cumplir metas de producción u objetivos de ventas."], 
        "universidades": ["UNP", "UDEP", "UPAO", "UTP"],
        "imagen": "https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?auto=format&fit=crop&w=600&q=80",
        "color": "#fef08a"
    },
    "Psicología": {
        "areas": ["Ayuda", "Comunicación", "Salud"], 
        "descripcion": "Estudio del comportamiento humano, salud mental, terapia clínica y psicología organizacional.", 
        "sueldo_promedio": "S/ 2,200 - S/ 4,500", 
        "ventajas": ["Enorme satisfacción personal al ayudar a las personas a superar sus problemas.", "Campo laboral amplio: clínicas, colegios, empresas (Recursos Humanos) o consulta propia.", "Te ayuda a entenderte mejor a ti mismo y tus relaciones interpersonales."], 
        "retos": ["Alta responsabilidad ética y emocional; debes saber separar tu vida personal de la de tus pacientes.", "Puede ser frustrante si los pacientes no avanzan o presentan casos muy complejos (desgaste emocional).", "El salario al inicio de la carrera (especialmente en el sector público) no suele ser muy alto."], 
        "universidades": ["UDEP", "UPAO", "UCV", "UTP"],
        "imagen": "https://images.unsplash.com/photo-1573497620053-ea5300f94f21?auto=format&fit=crop&w=600&q=80",
        "color": "#fbcfe8"
    },
    "Administración de Empresas": {
        "areas": ["Negocios", "Comunicación"], 
        "descripcion": "Gestión de organizaciones, recursos humanos, marketing, finanzas y estrategia de negocios.", 
        "sueldo_promedio": "S/ 2,800 - S/ 5,500", 
        "ventajas": ["Versatilidad extrema: puedes trabajar en cualquier sector y tipo de empresa.", "Fomenta el emprendimiento: te da las bases para crear tu propio negocio.", "Te permite desarrollar habilidades clave como liderazgo y toma de decisiones."], 
        "retos": ["Es una carrera muy común, por lo que hay mucha competencia en el mercado.", "La experiencia y los contactos (networking) valen más que el título en sí.", "Mucha presión por cumplir objetivos comerciales o manejar presupuestos ajustados."], 
        "universidades": ["UNP", "UDEP", "UPAO", "UCV", "UTP"],
        "imagen": "https://images.unsplash.com/photo-1556761175-5973dc0f32e7?auto=format&fit=crop&w=600&q=80",
        "color": "#fde68a"
    },
    "Enfermería": {
        "areas": ["Salud", "Ayuda"], 
        "descripcion": "Cuidado integral del paciente, asistencia en tratamientos y promoción de la salud comunitaria.", 
        "sueldo_promedio": "S/ 2,500 - S/ 4,800", 
        "ventajas": ["Trabajo con altísimo valor humano: salvas vidas y cuidas a quienes lo necesitan.", "Alta demanda a nivel nacional e internacional (es una profesión muy solicitada).", "Existen muchas especialidades: pediatría, cuidados intensivos, salud ocupacional, etc."], 
        "retos": ["Turnos rotativos (noches, fines de semana y feriados) que afectan el sueño.", "Alto nivel de estrés físico y emocional al tratar con enfermedades y dolor.", "El sueldo en el sector público puede ser modesto hasta que escalas por contrato o especialización."], 
        "universidades": ["UNP", "UPAO", "UCV", "UTP"],
        "imagen": "https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?auto=format&fit=crop&w=600&q=80",
        "color": "#ccfbf1"
    },
    "Ingeniería Ambiental": {
        "areas": ["Naturaleza", "Matemáticas"], 
        "descripcion": "Gestión de recursos naturales, evaluación de impactos ambientales y sostenibilidad.", 
        "sueldo_promedio": "S/ 2,800 - S/ 5,000", 
        "ventajas": ["Trabajas por una causa noble: proteger el planeta y mitigar el cambio climático.", "Alta demanda en industrias extractivas (minería, petróleo) que necesitan cumplir normativas.", "Campo en crecimiento gracias a las nuevas leyes de sostenibilidad empresarial."], 
        "retos": ["Muchas veces implica trabajo de campo en zonas alejadas o climas difíciles.", "A veces hay conflicto entre los intereses económicos de la empresa y el cuidado del ambiente.", "Las oportunidades laborales dependen mucho de la región y del sector industrial activo."], 
        "universidades": ["UNP", "UTP"],
        "imagen": "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?auto=format&fit=crop&w=600&q=80",
        "color": "#bbf7d0"
    },
    "Ingeniería Civil": {
        "areas": ["Matemáticas", "Tecnología"], 
        "descripcion": "Diseño, cálculo y ejecución de infraestructura: puentes, carreteras, edificios y obras hidráulicas.", 
        "sueldo_promedio": "S/ 3,000 - S/ 6,000", 
        "ventajas": ["Dejas una huella física en el mundo: construyes obras que duran décadas.", "Buenas expectativas salariales, especialmente en proyectos mineros o de gran envergadura.", "Existe una demanda constante de infraestructura en países en desarrollo."], 
        "retos": ["Alta carga académica: mucha matemática, física y horas de cálculo.", "Requiere trabajo de campo en obras, bajo el sol, polvo o lluvia.", "Alta responsabilidad: un error de cálculo puede costar vidas o millones en pérdidas."], 
        "universidades": ["UNP", "UDEP", "UPAO", "UTP"],
        "imagen": "https://images.unsplash.com/photo-1503387762-592deb58ef4e?auto=format&fit=crop&w=600&q=80",
        "color": "#fed7aa"
    },
    "Derecho": {
        "areas": ["Comunicación", "Negocios"], 
        "descripcion": "Estudio de leyes, defensa legal, resolución de conflictos, derecho corporativo y judicial.", 
        "sueldo_promedio": "S/ 2,500 - S/ 5,500", 
        "ventajas": ["Profesión con mucho prestigio y poder para influir en la sociedad.", "Amplio campo laboral: juzgados, notarías, empresas, política o consultoría.", "Desarrollas un pensamiento crítico y argumentativo muy fuerte."], 
        "retos": ["Requiere muchísima lectura, memorización de códigos y actualización normativa.", "Altamente competitivo; los primeros años suelen ser difíciles económicamente.", "Alto nivel de estrés por tratar con conflictos, delitos y personas en situaciones límite."], 
        "universidades": ["UNP", "UDEP", "UPAO", "UCV", "UTP"],
        "imagen": "https://images.unsplash.com/photo-1589391886645-d51941baf7fb?auto=format&fit=crop&w=600&q=80",
        "color": "#e9d5ff"
    },
    "Medicina Humana": {
        "areas": ["Salud", "Ayuda"], 
        "descripcion": "Diagnóstico, tratamiento y prevención de enfermedades para salvar y mejorar vidas.", 
        "sueldo_promedio": "S/ 4,000 - S/ 8,000+", 
        "ventajas": ["La profesión con mayor respeto y admiración social.", "Satisfacción inmensa de salvar vidas y diagnosticar enfermedades complejas.", "Posibilidad de especializarse en áreas muy bien pagadas (cirugía, cardiología, etc.)."], 
        "retos": ["Carrera larguísima: 6 o 7 años de estudio + 1 de internado + 3 a 5 de especialidad.", "Nivel de estrés extremo: tus decisiones afectan directamente la vida de las personas.", "Guardias nocturnas, poco sueño y sacrificio de la vida personal y familiar."], 
        "universidades": ["UNP", "UDEP", "UPAO", "UCV"],
        "imagen": "https://images.unsplash.com/photo-1537368910025-700350fe46c7?auto=format&fit=crop&w=600&q=80",
        "color": "#fecdd3"
    },
    "Arquitectura": {
        "areas": ["Tecnología", "Comunicación", "Matemáticas"], 
        "descripcion": "Diseño de espacios habitables, edificios, paisajismo y planificación urbana.", 
        "sueldo_promedio": "S/ 2,800 - S/ 5,500", 
        "ventajas": ["Carrera creativa y técnica: puedes expresar tu arte en proyectos reales.", "Alta demanda en el sector inmobiliario y de construcción.", "Posibilidad de emprender con tu propio estudio de diseño."], 
        "retos": ["Las entregas de proyectos (maquetas, planos) implican desvelarse y pasar noches en vela.", "Requiere una inversión considerable en materiales y software durante la carrera.", "Si trabajas de forma independiente, los ingresos pueden ser irregulares."], 
        "universidades": ["UDEP", "UPAO", "UCV", "UTP"],
        "imagen": "https://images.unsplash.com/photo-1503387762-592deb58ef4e?auto=format&fit=crop&w=600&q=80",
        "color": "#e2e8f0"
    },
    "Contabilidad": {
        "areas": ["Negocios", "Matemáticas"], 
        "descripcion": "Gestión financiera, auditoría, control de tributos y asesoría contable.", 
        "sueldo_promedio": "S/ 2,500 - S/ 4,500", 
        "ventajas": ["Empleabilidad casi garantizada: toda empresa, grande o pequeña, necesita un contador.", "Trabajo mayormente de oficina y con horarios más predecibles que otras carreras.", "Puedes trabajar de forma independiente asesorando a múltiples clientes."], 
        "retos": ["Trabajo muy rutinario y metódico; si no te gusta la monotonía, puede ser aburrido.", "Alta presión en fechas de cierre de mes o declaración de impuestos.", "Debes tener ética inquebrantable y estar atento a cambios tributarios constantes."], 
        "universidades": ["UNP", "UDEP", "UPAO", "UCV", "UTP"],
        "imagen": "https://images.unsplash.com/photo-1554224155-6726b3ff858f?auto=format&fit=crop&w=600&q=80",
        "color": "#fef3c7"
    },
    "Comunicación Social": {
        "areas": ["Comunicación", "Negocios"], 
        "descripcion": "Periodismo, marketing digital, gestión de redes sociales y relaciones públicas.", 
        "sueldo_promedio": "S/ 2,200 - S/ 4,200", 
        "ventajas": ["Trabajo dinámico, creativo y nunca monótono.", "Alta demanda de creadores de contenido y community managers en la era digital.", "Puedes trabajar en televisión, radio, agencias o de forma independiente."], 
        "retos": ["Salarios iniciales suelen ser bajos; se gana más con experiencia o proyectos propios.", "Sector muy competitivo y en constante cambio tecnológico.", "Horarios irregulares si trabajas en periodismo o cobertura de eventos."], 
        "universidades": ["UDEP", "UPAO", "UCV", "UTP"],
        "imagen": "https://images.unsplash.com/photo-1557804506-669a67965ba0?auto=format&fit=crop&w=600&q=80",
        "color": "#fbcfe8"
    },
    "Odontología": {
        "areas": ["Salud", "Ayuda"], 
        "descripcion": "Prevención, diagnóstico y tratamiento de enfermedades de los dientes y la boca.", 
        "sueldo_promedio": "S/ 3,000 - S/ 6,000", 
        "ventajas": ["Permite combinar la salud con la estética y el trabajo manual fino.", "Muy buena rentabilidad si montas tu propia clínica dental.", "Horarios más flexibles que la medicina general si trabajas en consultorio."], 
        "retos": ["Alta inversión económica: los materiales e instrumentos son costosos.", "Dolores de espalda y cuello por pasar horas inclinado atendiendo pacientes.", "Requiere paciencia para tratar con personas que tienen miedo o dolor."], 
        "universidades": ["UNP", "UPAO", "UCV"],
        "imagen": "https://images.unsplash.com/photo-1606811841689-23dfddce3e95?auto=format&fit=crop&w=600&q=80",
        "color": "#e0f2fe"
    },
    "Ingeniería Electrónica": {
        "areas": ["Tecnología", "Matemáticas"], 
        "descripcion": "Diseño de circuitos, sistemas de automatización, telecomunicaciones y robótica.", 
        "sueldo_promedio": "S/ 3,200 - S/ 5,800", 
        "ventajas": ["Parte fundamental de la revolución tecnológica: automatización e Industria 4.0.", "Buenos salarios en minería, telecomunicaciones y sector energético.", "Aplicable a casi cualquier dispositivo electrónico que uses a diario."], 
        "retos": ["Carrera con un nivel de dificultad técnica muy alto (física y cálculo puro).", "Requiere mucha práctica en laboratorios; no todo es teoría.", "Debes mantenerte actualizado en tecnologías que cambian muy rápido."], 
        "universidades": ["UNP", "UDEP", "UTP"],
        "imagen": "https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=600&q=80",
        "color": "#bfdbfe"
    },
    "Educación": {
        "areas": ["Comunicación", "Ayuda"], 
        "descripcion": "Formación integral de niños y adolescentes, pedagogía y gestión escolar.", 
        "sueldo_promedio": "S/ 2,000 - S/ 3,800", 
        "ventajas": ["Trabajo con alto impacto social y humano; formas a las futuras generaciones.", "Estabilidad laboral si logras ingresar a la carrera pública magisterial (nombramiento).", "Tienes más tiempo libre (vacaciones escolares) que en otros trabajos."], 
        "retos": ["Salarios no muy altos en el sector público o en colegios privados pequeños.", "Alta carga de trabajo fuera del aula: preparar clases, corregir exámenes, lidiar con padres.", "Requiere mucha paciencia para manejar grupos de alumnos con distintas conductas."], 
        "universidades": ["UNP", "UDEP", "UTP"],
        "imagen": "https://images.unsplash.com/photo-1503676260728-1c00da094a0b?auto=format&fit=crop&w=600&q=80",
        "color": "#fde68a"
    }
}

FAQ = {
    "No se que carrera elegir": "Empieza por identificar tus intereses y conversa con un orientador.",
    "Que universidades hay en Piura": "Puedes investigar UNP, UDEP, UPAO, UCV y UTP."
}

# ===================== ESTILOS MODERNOS (CSS AVANZADO) =====================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

/* Base y fondo */
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background-color: #f8fafc; }
.block-container { max-width: 1240px; padding-top: 1rem; padding-bottom: 3rem; }
header[data-testid="stHeader"] { background: transparent; }

/* Ocultar footer y menú */
#MainMenu {visibility: hidden;} footer {visibility: hidden;}

/* Navbar superior */
.nav-container { display: flex; align-items: center; justify-content: space-between; background: white; padding: 15px 30px; border-radius: 20px; box-shadow: 0 4px 20px rgba(0,0,0,0.05); margin-bottom: 20px; }
.logo { font-size: 24px; font-weight: 800; color: #1e1b4b; display: flex; align-items: center; gap: 10px; }
.logo span { color: #7c3aed; }

/* Botones personalizados */
.stButton button { border-radius: 12px; border: none; font-weight: 600; transition: all 0.3s ease; background-color: #f1f5f9; color: #1e1b4b; }
.stButton button:hover { transform: translateY(-2px); box-shadow: 0 10px 20px rgba(124, 58, 237, 0.2); background-color: #ede9fe; color: #7c3aed; }
.stFormSubmitButton button { background-color: #7c3aed !important; color: white !important; border-radius: 12px; min-height: 45px; font-size: 16px; }
.stFormSubmitButton button:hover { background-color: #6d28d9 !important; box-shadow: 0 8px 20px rgba(124, 58, 237, 0.3); }

/* Hero Section */
.hero-modern { background: linear-gradient(135deg, #f5f3ff 0%, #ede9fe 100%); border-radius: 30px; padding: 50px; display: flex; align-items: center; justify-content: space-between; margin-bottom: 40px; position: relative; overflow: hidden; }
.hero-text { max-width: 50%; z-index: 2; }
.hero-text h1 { font-size: 3.5rem; font-weight: 800; color: #1e1b4b; line-height: 1.1; margin-bottom: 20px; }
.hero-text h1 span { color: #7c3aed; }
.hero-text p { font-size: 1.1rem; color: #475569; margin-bottom: 30px; line-height: 1.6; }
.hero-image { width: 45%; border-radius: 20px; box-shadow: 0 20px 40px rgba(0,0,0,0.1); object-fit: cover; background-color: #e2e8f0; }
.hero-badge { display: inline-block; background: #ddd6fe; color: #6d28d9; padding: 6px 14px; border-radius: 20px; font-size: 12px; font-weight: 700; letter-spacing: 1px; margin-bottom: 15px; }

/* Tarjetas de características */
.feature-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 15px; margin-bottom: 40px; }
.feature-card { background: white; border-radius: 16px; padding: 20px; box-shadow: 0 4px 15px rgba(0,0,0,0.03); display: flex; flex-direction: column; gap: 10px; border: 1px solid #f1f5f9; transition: 0.3s; }
.feature-card:hover { transform: translateY(-5px); box-shadow: 0 10px 25px rgba(0,0,0,0.08); }
.feature-icon { font-size: 24px; background: #f8fafc; width: 45px; height: 45px; display: flex; align-items: center; justify-content: center; border-radius: 12px; }
.feature-title { font-size: 14px; font-weight: 700; color: #1e293b; }
.feature-desc { font-size: 12px; color: #64748b; line-height: 1.4; }

/* Tarjetas de carreras */
.career-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 20px; }
.career-card-modern { background: white; border-radius: 20px; overflow: hidden; box-shadow: 0 4px 15px rgba(0,0,0,0.05); border: 1px solid #f1f5f9; transition: 0.3s; display: flex; flex-direction: column; }
.career-card-modern:hover { transform: translateY(-5px); box-shadow: 0 15px 30px rgba(0,0,0,0.1); }
.career-img { width: 100%; height: 120px; object-fit: cover; background-color: #f1f5f9; }
.career-content { padding: 15px; display: flex; flex-direction: column; flex-grow: 1; }
.career-content h4 { font-size: 15px; font-weight: 700; color: #1e293b; margin: 0 0 8px 0; }
.career-content p { font-size: 12px; color: #64748b; line-height: 1.5; margin-bottom: 15px; flex-grow: 1; }

/* ESTILOS AVANZADOS PARA FORMULARIOS (TEST) */
[data-testid="stForm"] { background: linear-gradient(180deg, #f8fafc 0%, #ffffff 100%); border-radius: 24px; padding: 35px; box-shadow: 0 15px 50px rgba(0,0,0,0.08); border: 2px solid #ede9fe; }
.stTextInput > div > div > input, .stSelectbox > div > div > div, .stMultiSelect > div > div > div { border-radius: 12px !important; border: 2px solid #e2e8f0 !important; background-color: #ffffff !important; padding: 10px 15px !important; font-size: 15px !important; }
.stTextInput > div > div > input:focus, .stSelectbox > div > div > div:focus, .stMultiSelect > div > div > div:focus { border-color: #7c3aed !important; box-shadow: 0 0 0 3px rgba(124, 58, 237, 0.15) !important; }
div[role="radiogroup"] { background: #ffffff; padding: 15px; border-radius: 16px; border: 2px solid #e2e8f0; box-shadow: 0 4px 10px rgba(0,0,0,0.02); gap: 10px; }
div[role="radiogroup"] label { font-weight: 500; color: #334155; }
.stRadio > div { gap: 10px; }
.stSlider > div > div > div > div { background-color: #7c3aed !important; }

/* Chat Moderno (sin espacios vacíos) */
.chat-bot { background: #ffffff; border: 1px solid #e2e8f0; border-radius: 20px 20px 20px 5px; padding: 16px 20px; margin: 10px 0; max-width: 80%; color: #1e293b; box-shadow: 0 2px 10px rgba(0,0,0,0.02); }
.chat-user { background: linear-gradient(135deg, #7c3aed, #a78bfa); color: white; border-radius: 20px 20px 5px 20px; padding: 16px 20px; margin: 10px 0 10px auto; max-width: 80%; box-shadow: 0 4px 15px rgba(124, 58, 237, 0.3); }

/* Autenticación */
.auth-wrap { max-width: 450px; margin: 5vh auto; background: white; padding: 40px; border-radius: 24px; box-shadow: 0 20px 40px rgba(0,0,0,0.08); border: 1px solid #f1f5f9; }
.auth-wrap h1 { text-align: center; font-size: 2rem; font-weight: 800; color: #1e1b4b; margin-bottom: 5px; }
.auth-wrap p { text-align: center; color: #64748b; margin-bottom: 25px; }

/* Tarjetas de Recursos (más coloridas) */
.resource-card { background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%); border-radius: 24px; padding: 30px; box-shadow: 0 10px 30px rgba(0,0,0,0.05); border: 2px solid #ede9fe; text-align: center; transition: 0.3s; height: 100%; display: flex; flex-direction: column; justify-content: space-between; }
.resource-card:hover { transform: translateY(-8px); box-shadow: 0 20px 40px rgba(124, 58, 237, 0.15); border-color: #c4b5fd; }
.resource-icon { font-size: 48px; margin-bottom: 20px; }
.resource-title { font-size: 1.2rem; font-weight: 800; color: #1e1b4b; margin-bottom: 10px; }
.resource-desc { font-size: 14px; color: #64748b; margin-bottom: 25px; line-height: 1.5; }

/* Tarjetas de Comparación */
.compare-card { background: white; border-radius: 24px; padding: 30px; box-shadow: 0 10px 30px rgba(0,0,0,0.05); border-top: 6px solid #7c3aed; margin-bottom: 20px; }
.compare-card-2 { border-top: 6px solid #3b82f6; }
.compare-title { font-size: 1.5rem; font-weight: 800; color: #1e1b4b; margin-bottom: 15px; }
.compare-desc { font-size: 15px; color: #475569; line-height: 1.6; margin-bottom: 20px; }
.compare-row { display: flex; margin-bottom: 12px; align-items: flex-start; }
.compare-label { font-weight: 700; color: #1e293b; width: 120px; flex-shrink: 0; }
.compare-value { color: #64748b; }

/* Media Query */
@media(max-width: 768px) {
    .hero-modern { flex-direction: column; padding: 30px; }
    .hero-text { max-width: 100%; }
    .hero-image { width: 100%; margin-top: 20px; }
    .feature-grid { grid-template-columns: repeat(2, 1fr); }
}
</style>
""", unsafe_allow_html=True)

# ===================== MYSQL =====================
def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "orientajoven"),
        autocommit=True
    )

def hash_password(password: str) -> str:
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 200000)
    return salt.hex() + "$" + digest.hex()

def verify_password(password: str, stored: str) -> bool:
    try:
        salt_hex, digest_hex = stored.split("$")
        digest = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt_hex), 200000)
        return hmac.compare_digest(digest.hex(), digest_hex)
    except (ValueError, TypeError):
        return False

def create_user(nombre, correo, password):
    conn = get_db(); cur = conn.cursor()
    try:
        cur.execute("INSERT INTO usuarios (nombre, correo, password_hash) VALUES (%s,%s,%s)", (nombre, correo.lower(), hash_password(password)))
        return True, "Cuenta creada correctamente. Ya puedes iniciar sesión."
    except mysql.connector.IntegrityError:
        return False, "Ese correo ya está registrado. Intenta iniciar sesión."
    finally:
        cur.close(); conn.close()

def authenticate(correo, password):
    conn = get_db(); cur = conn.cursor(dictionary=True)
    try:
        cur.execute("SELECT id, nombre, correo, password_hash FROM usuarios WHERE correo=%s", (correo.lower(),))
        user = cur.fetchone()
        if user and verify_password(password, user["password_hash"]):
            return user
        return None
    finally:
        cur.close(); conn.close()

if "logged_in" not in st.session_state: st.session_state.logged_in = False
if "page" not in st.session_state: st.session_state.page = "Inicio"
if "messages" not in st.session_state:
    st.session_state.messages = [{"role":"assistant", "content":"¡Hola! Soy tu asistente vocacional. Estoy aquí para escucharte y ayudarte a explorar tu futuro. ¿Cómo te sientes hoy respecto a la elección de tu carrera?"}]

# ===================== PANTALLA DE LOGIN =====================
def auth_screen():
    st.markdown('<div class="auth-wrap">', unsafe_allow_html=True)
    st.markdown('<h1>🎓 Orienta<span style="color:#7c3aed">Joven</span></h1><p>Descubre hoy tu futuro</p>', unsafe_allow_html=True)
    tab_login, tab_register = st.tabs(["Iniciar sesión", "Crear cuenta"])
    with tab_login:
        with st.form("login_form"):
            correo = st.text_input("Correo electrónico", placeholder="tucorreo@ejemplo.com")
            password = st.text_input("Contraseña", type="password")
            submit = st.form_submit_button("Ingresar a mi cuenta", use_container_width=True)
        if submit:
            try:
                user = authenticate(correo.strip(), password)
                if user:
                    st.session_state.logged_in = True
                    st.session_state.user = {"id":user["id"], "nombre":user["nombre"], "correo":user["correo"]}
                    st.session_state.page = "Inicio"
                    st.rerun()
                else: st.error("Correo o contraseña incorrectos.")
            except Error: st.error("No se pudo conectar con MySQL. Verifica XAMPP.")
    with tab_register:
        with st.form("register_form"):
            nombre = st.text_input("Nombre completo")
            correo_nuevo = st.text_input("Correo electrónico", placeholder="tucorreo@ejemplo.com")
            pass1 = st.text_input("Contraseña", type="password", help="Mínimo 8 caracteres.")
            pass2 = st.text_input("Confirmar contraseña", type="password")
            submit_reg = st.form_submit_button("Crear mi cuenta", use_container_width=True)
        if submit_reg:
            if not nombre.strip() or not correo_nuevo.strip() or not pass1:
                st.warning("Completa todos los campos.")
            elif not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", correo_nuevo.strip()):
                st.warning("Escribe un correo electrónico válido.")
            elif len(pass1) < 8: st.warning("La contraseña debe tener al menos 8 caracteres.")
            elif pass1 != pass2: st.warning("Las contraseñas no coinciden.")
            else:
                try:
                    ok, msg = create_user(nombre.strip(), correo_nuevo.strip(), pass1)
                    (st.success if ok else st.warning)(msg)
                except Error: st.error("No se pudo conectar con MySQL. Verifica la base de datos.")
    st.markdown('</div>', unsafe_allow_html=True)

if not st.session_state.logged_in:
    auth_screen()
    st.stop()

# ===================== NAVEGACIÓN MODERNA =====================
st.markdown(f"""
<div class="nav-container">
    <div class="logo">🎓 Orienta<span>Joven</span></div>
    <div style="display:flex; gap:10px;">
        <span style="color:#64748b; font-size:14px; margin-right:15px;">Hola, <b>{st.session_state.user['nombre'].split()[0]}</b></span>
    </div>
</div>
""", unsafe_allow_html=True)

# Botones de navegación
col_nav1, col_nav2, col_nav3, col_nav4, col_nav5, col_nav6, col_nav7 = st.columns(7)
with col_nav1:
    if st.button("🏠 Inicio", key="nav_inicio", use_container_width=True): st.session_state.page="Inicio"; st.rerun()
with col_nav2:
    if st.button("📚 Carreras", key="nav_carreras", use_container_width=True): st.session_state.page="Carreras"; st.rerun()
with col_nav3:
    if st.button("📝 Test", key="nav_test", use_container_width=True): st.session_state.page="Test"; st.rerun()
with col_nav4:
    if st.button("📊 Comparar", key="nav_comparar", use_container_width=True): st.session_state.page="Comparar"; st.rerun()
with col_nav5:
    if st.button("💬 Chat", key="nav_chat", use_container_width=True): st.session_state.page="Chat"; st.rerun()
with col_nav6:
    if st.button("🏫 Recursos", key="nav_recursos", use_container_width=True): st.session_state.page="Recursos"; st.rerun()
with col_nav7:
    if st.button("🚪 Salir", key="logout", use_container_width=True):
        st.session_state.logged_in=False; st.session_state.user=None; st.rerun()

# ===================== PÁGINAS =====================
page = st.session_state.page

if page == "Inicio":
    st.markdown("""
    <div class="hero-modern">
        <div class="hero-text">
            <span class="hero-badge">TU FUTURO EMPIEZA AQUÍ</span>
            <h1>Conoce, explora<br>y elige <span>tu camino</span></h1>
            <p>OrientaJoven te brinda las herramientas necesarias para descubrir tus intereses, conocer las carreras profesionales y tomar una decisión informada sobre tu futuro.</p>
            <div style="display:flex; gap:15px;">
                <a href="#" target="_self" style="background:#7c3aed; color:white; padding:12px 24px; border-radius:12px; font-weight:600; text-decoration:none; display:inline-block;">Realizar test vocacional →</a>
                <a href="#" target="_self" style="background:white; color:#1e1b4b; border:1px solid #e2e8f0; padding:12px 24px; border-radius:12px; font-weight:600; text-decoration:none; display:inline-block;">Ver cómo funciona</a>
            </div>
        </div>
        <img src="https://images.unsplash.com/photo-1522202176988-66273c2fd55f?auto=format&fit=crop&w=800&q=80" class="hero-image" alt="Estudiantes de secundaria">
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""""", unsafe_allow_html=True)

    st.markdown('<h2 style="font-size:1.8rem; font-weight:800; color:#1e1b4b; margin-bottom:5px;">Carreras más exploradas</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color:#64748b; margin-bottom:20px;">Conoce algunas de las carreras que más interesan a los estudiantes.</p>', unsafe_allow_html=True)

    picks = ["Ingeniería de Sistemas", "Medicina Humana", "Administración de Empresas", "Ingeniería Civil", "Psicología"]
    
    cols = st.columns(5)
    for col, name in zip(cols, picks):
        with col:
            carrera = CARRERAS[name]
            st.markdown(f"""
            <div class="career-card-modern">
                <img src="{carrera['imagen']}" class="career-img" alt="{name}">
                <div class="career-content">
                    <h4>{name}</h4>
                    <p>{carrera['descripcion'][:80]}...</p>
                </div>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"Ver carrera →", key=f"home_{name}", use_container_width=True):
                st.session_state.selected_career = name
                st.session_state.page = "Carreras"
                st.rerun()

elif page == "Chat":
    st.markdown('<h2 style="font-size:2rem; font-weight:800; color:#1e1b4b; margin-bottom:5px;">Asistente virtual</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color:#64748b; margin-bottom:20px;">Un espacio para explorar tu vocación y resolver tus dudas.</p>', unsafe_allow_html=True)
    
    # Burbujas de chat sin contenedor con altura fija (elimina el espacio en blanco)
    for m in st.session_state.messages:
        cls = "chat-bot" if m["role"] == "assistant" else "chat-user"
        st.markdown(f'<div class="{cls}">{m["content"]}</div>', unsafe_allow_html=True)
        
    prompt = st.chat_input("Escribe tu consulta...")
    if prompt:
        st.session_state.messages.append({"role":"user","content":prompt})
        texto = prompt.lower()
        if any(w in texto for w in ["miedo","ansiedad","estrés","confundido","duda","presión","triste"]):
            respuesta = "Es normal tener dudas al pensar en el futuro. Puedes tomarte tu tiempo. ¿Qué aspecto de elegir una carrera te preocupa más?"
        elif any(w in texto for w in ["padres","familia","mamá","papá"]): 
            respuesta = "La opinión de tu familia puede ser importante, pero también lo son tus intereses. ¿Has podido conversar con ellos sobre lo que te gusta?"
        elif any(w in texto for w in ["comput","sistema","software","tecnolog"]): 
            respuesta = "¡Qué interesante! Ingeniería de Sistemas puede ser una opción. Puedes revisar su descripción, ventajas y retos en Explorar carreras."
        elif any(w in texto for w in ["hola","buenos","buenas"]): 
            respuesta = "¡Hola! ¿Hay alguna carrera o área que te llame la atención?"
        else: 
            respuesta = "Te leo. Puedes contarme tus intereses o dudas; también puedes realizar el test vocacional para explorar opciones."
        st.session_state.messages.append({"role":"assistant","content":respuesta}); st.rerun()

elif page == "Escucha":
    st.markdown('<h2 style="font-size:2rem; font-weight:800; color:#1e1b4b; margin-bottom:5px;">Espacio de escucha</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color:#64748b; margin-bottom:20px;">Un espacio para ordenar tus ideas antes de tomar decisiones.</p>', unsafe_allow_html=True)
    
    st.markdown('<div style="background:#f3e8ff; border-radius:15px; padding:20px; margin-bottom:20px;"><h3 style="color:#7c3aed; margin:0;">💡 Recuerda</h3><p style="color:#475569; margin-top:5px;">La orientación vocacional no consiste solamente en elegir un título; también implica reconocer tus intereses, habilidades y expectativas.</p></div>', unsafe_allow_html=True)
    
    t1,t2,t3=st.tabs(["Test de reflexión","Pausa de respiración","Consejos"])
    with t1:
        q1=st.slider("¿Sientes presión de tu familia?",0,10,5); q2=st.slider("¿Te preocupa tu futuro?",0,10,5); q3=st.slider("¿Te cuesta identificar tus intereses?",0,10,5)
        if st.button("Ver reflexión"):
            total=q1+q2+q3
            if total<10: st.success("Parece que tienes algunas ideas claras. Sigue explorando a tu ritmo.")
            elif total<20: st.info("Es normal sentir cierta presión. Conversar con alguien de confianza puede ayudarte.")
            else: st.warning("Parece que estás viviendo bastante presión. Considera conversar con un orientador o profesional de confianza.")
    with t2:
        st.write("Prueba una pausa tranquila: inhala suavemente, mantén el aire unos segundos y exhala lentamente. Repite a tu propio ritmo.")
    with t3:
        for title,body in [("No tienes que decidir todo ahora","Una carrera es un punto de partida y tus intereses pueden evolucionar."),("Diferencia tus deseos de las expectativas","Piensa qué actividades disfrutas y qué esperas de tu futuro."),("La vocación se construye","Investigar, conversar y probar actividades ayuda a conocerte.")]:
            with st.expander(title): st.write(body)

elif page == "Test":
    st.markdown('<h2 style="font-size:2rem; font-weight:800; color:#1e1b4b; margin-bottom:5px;">Test de orientación vocacional</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color:#64748b; margin-bottom:20px;">Responde según tus intereses. El resultado es una orientación inicial.</p>', unsafe_allow_html=True)
    
    with st.form("form_test"):
        q1=st.multiselect("1. ¿Qué áreas te generan más curiosidad?",["Tecnología y Computación","Ciencias de la Salud","Negocios y Economía","Arte y Comunicación","Ciencias Sociales y Ayuda","Matemáticas y Física","Naturaleza y Medio Ambiente"],max_selections=3)
        q2=st.radio("2. ¿Cómo prefieres pasar tu tiempo libre?",["Navegando/programando","Leyendo sobre salud/mente","Organizando/vendiendo","Dibujando/creando","Deporte/naturaleza","Resolviendo problemas matemáticos"])
        q3=st.selectbox("3. ¿Qué ambiente laboral te imaginas?",["Oficina con tecnología","Hospital o clínica","Empresa o banco","Estudio creativo","Escuela u ONG","Obra o planta","Campo abierto"])
        q4=st.radio("4. ¿Qué habilidad te representa?",["Pensamiento lógico","Empatía","Liderazgo","Creatividad","Comunicación","Análisis de datos"])
        q5=st.radio("5. ¿Cómo tomas decisiones?",["Con datos y lógica","Con intuición","Consultando a expertos","Pensando en los demás"])
        q6=st.radio("6. ¿Qué te motivaría más?",["Resolver problemas complejos","Ayudar a personas","Buen salario","Expresar creatividad","Descubrir cosas nuevas"])
        q7=st.slider('7. “Me gustaría ayudar directamente a las personas”.',1,5,3)
        submitted=st.form_submit_button("Descubrir mi vocación",use_container_width=True)
    if submitted:
        if not q1: st.warning("Selecciona al menos un área.")
        else:
            puntajes={c:0 for c in CARRERAS}
            areas_map={"Tecnología y Computación":["Ingeniería de Sistemas","Ingeniería Electrónica"],"Ciencias de la Salud":["Enfermería","Psicología","Medicina Humana","Odontología"],"Negocios y Economía":["Administración de Empresas","Ingeniería Industrial","Contabilidad"],"Arte y Comunicación":["Comunicación Social","Arquitectura"],"Ciencias Sociales y Ayuda":["Psicología","Derecho","Educación"],"Matemáticas y Física":["Ingeniería Civil","Ingeniería Industrial","Contabilidad"],"Naturaleza y Medio Ambiente":["Ingeniería Ambiental"]}
            for area in q1:
                for carrera in areas_map.get(area,[]): puntajes[carrera]+=3
            if "programando" in q2: puntajes["Ingeniería de Sistemas"]+=2
            if "salud" in q2: puntajes["Enfermería"]+=2; puntajes["Psicología"]+=2; puntajes["Medicina Humana"]+=2
            if "Organizando" in q2: puntajes["Administración de Empresas"]+=2; puntajes["Contabilidad"]+=1
            if "naturaleza" in q2: puntajes["Ingeniería Ambiental"]+=2
            if "tecnología" in q3: puntajes["Ingeniería de Sistemas"]+=3; puntajes["Ingeniería Electrónica"]+=2
            if "hospital" in q3: puntajes["Enfermería"]+=3; puntajes["Psicología"]+=3; puntajes["Medicina Humana"]+=3; puntajes["Odontología"]+=3
            if "empresa" in q3: puntajes["Administración de Empresas"]+=3; puntajes["Contabilidad"]+=2
            if "creativo" in q3: puntajes["Comunicación Social"]+=3; puntajes["Arquitectura"]+=2
            if "escuela" in q3 or "ONG" in q3: puntajes["Psicología"]+=2; puntajes["Educación"]+=3; puntajes["Derecho"]+=2
            if "obra" in q3 or "planta" in q3: puntajes["Ingeniería Industrial"]+=3; puntajes["Ingeniería Civil"]+=3
            if "lógico" in q4: puntajes["Ingeniería de Sistemas"]+=2; puntajes["Ingeniería Civil"]+=2
            if "Empatía" in q4: puntajes["Psicología"]+=2; puntajes["Enfermería"]+=2; puntajes["Medicina Humana"]+=2
            if "Liderazgo" in q4: puntajes["Administración de Empresas"]+=2; puntajes["Derecho"]+=1
            if "Creatividad" in q4: puntajes["Comunicación Social"]+=2; puntajes["Arquitectura"]+=2
            if "datos" in q5: puntajes["Ingeniería de Sistemas"]+=1; puntajes["Contabilidad"]+=2
            if "demás" in q5: puntajes["Psicología"]+=1; puntajes["Derecho"]+=2
            if "Resolver problemas" in q6: puntajes["Ingeniería de Sistemas"]+=3; puntajes["Ingeniería Civil"]+=2
            if "Ayudar" in q6: puntajes["Enfermería"]+=3; puntajes["Psicología"]+=3; puntajes["Medicina Humana"]+=3; puntajes["Educación"]+=2
            if "salario" in q6: puntajes["Administración de Empresas"]+=3; puntajes["Ingeniería Industrial"]+=2; puntajes["Contabilidad"]+=2
            if "creatividad" in q6: puntajes["Comunicación Social"]+=3; puntajes["Arquitectura"]+=3
            if "naturaleza" in q6: puntajes["Ingeniería Ambiental"]+=3
            if q7>=4:
                for c in ["Psicología","Enfermería","Medicina Humana","Educación"]: puntajes[c]+=q7
            st.markdown("### Tus tres carreras con mayor afinidad")
            for i,(nombre,puntos) in enumerate(sorted(puntajes.items(),key=lambda x:x[1],reverse=True)[:3]):
                if puntos>0:
                    with st.container(border=True):
                        st.markdown(f"**#{i+1} · {nombre}**")
                        st.write(CARRERAS[nombre]["descripcion"])
                        st.progress(min(puntos/20,1.0),text=f"Afinidad: {puntos} puntos")
            st.info("Explora las fichas de carrera y conversa con un orientador antes de tomar una decisión.")

elif page == "Carreras":
    st.markdown('<h2 style="font-size:2rem; font-weight:800; color:#1e1b4b; margin-bottom:20px;">Explora las carreras profesionales</h2>', unsafe_allow_html=True)
    
    nombres = list(CARRERAS.keys())
    default = st.session_state.get("selected_career", nombres[0])
    idx = nombres.index(default) if default in nombres else 0
    
    nombre = st.selectbox("Selecciona una carrera para ver su ficha", nombres, index=idx)
    st.session_state.selected_career = nombre
    datos_c = CARRERAS[nombre]

    # Ficha con st.image (nativo y robusto)
    col_img, col_info = st.columns([1, 2])
    with col_img:
        try:
            st.image(datos_c['imagen'], use_container_width=True)
        except:
            st.info("Imagen no disponible")
    with col_info:
        st.markdown(f'<h1 style="font-size:2.5rem; font-weight:800; color:#1e1b4b; margin-bottom:10px;">{nombre}</h1>', unsafe_allow_html=True)
        st.markdown(f'<p style="font-size:1.1rem; color:#475569; line-height:1.6; margin-bottom:20px;">{datos_c["descripcion"]}</p>', unsafe_allow_html=True)
        st.markdown(f'<div style="background:#f3e8ff; color:#7c3aed; padding:12px 20px; border-radius:12px; display:inline-block; font-weight:700; font-size:1.1rem;">💵 Sueldo promedio: {datos_c["sueldo_promedio"]}</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    
    col_v, col_r = st.columns(2)
    with col_v:
        st.markdown('<h3 style="color:#10b981; font-size:1.5rem; margin-bottom:15px;">✅ Ventajas</h3>', unsafe_allow_html=True)
        for x in datos_c["ventajas"]:
            st.markdown(f'<div style="background:#ecfdf5; border-left:5px solid #10b981; padding:18px; border-radius:12px; margin-bottom:12px; color:#065f46; font-size:15px; box-shadow:0 4px 10px rgba(16, 185, 129, 0.1);">{x}</div>', unsafe_allow_html=True)
    with col_r:
        st.markdown('<h3 style="color:#f59e0b; font-size:1.5rem; margin-bottom:15px;">⚠️ Retos y desafíos</h3>', unsafe_allow_html=True)
        for x in datos_c["retos"]:
            st.markdown(f'<div style="background:#fffbeb; border-left:5px solid #f59e0b; padding:18px; border-radius:12px; margin-bottom:12px; color:#92400e; font-size:15px; box-shadow:0 4px 10px rgba(245, 158, 11, 0.1);">{x}</div>', unsafe_allow_html=True)

    st.markdown('<h3 style="margin-top:30px; font-size:1.5rem;">🏫 Universidades para investigar</h3>', unsafe_allow_html=True)
    st.markdown(f'<div style="background:white; padding:20px; border-radius:15px; border:1px solid #e2e8f0; font-size:16px; color:#334155;">{" · ".join([f"<b>{u}</b>" for u in datos_c["universidades"]])}</div>', unsafe_allow_html=True)

elif page == "Comparar":
    st.markdown('<h2 style="font-size:2rem; font-weight:800; color:#1e1b4b; margin-bottom:5px;">Compara carreras</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color:#64748b; margin-bottom:20px;">Selecciona dos opciones para revisar sus características lado a lado.</p>', unsafe_allow_html=True)
    
    c1,c2=st.columns(2); names=list(CARRERAS.keys())
    with c1: ca=st.selectbox("Primera carrera",names,index=0)
    with c2: cb=st.selectbox("Segunda carrera",names,index=1)
    
    if ca==cb: st.info("Selecciona dos carreras diferentes para compararlas.")
    else:
        col1, col2 = st.columns(2)
        with col1:
            d = CARRERAS[ca]
            st.markdown(f"""
            <div class="compare-card">
                <div class="compare-title">{ca}</div>
                <div class="compare-desc">{d['descripcion']}</div>
                <div class="compare-row"><span class="compare-label">Áreas:</span> <span class="compare-value">{", ".join(d['areas'])}</span></div>
                <div class="compare-row"><span class="compare-label">Sueldo:</span> <span class="compare-value" style="color:#7c3aed; font-weight:bold;">{d['sueldo_promedio']}</span></div>
                <div class="compare-row"><span class="compare-label">Universidades:</span> <span class="compare-value">{", ".join(d['universidades'])}</span></div>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            d = CARRERAS[cb]
            st.markdown(f"""
            <div class="compare-card compare-card-2">
                <div class="compare-title">{cb}</div>
                <div class="compare-desc">{d['descripcion']}</div>
                <div class="compare-row"><span class="compare-label">Áreas:</span> <span class="compare-value">{", ".join(d['areas'])}</span></div>
                <div class="compare-row"><span class="compare-label">Sueldo:</span> <span class="compare-value" style="color:#3b82f6; font-weight:bold;">{d['sueldo_promedio']}</span></div>
                <div class="compare-row"><span class="compare-label">Universidades:</span> <span class="compare-value">{", ".join(d['universidades'])}</span></div>
            </div>
            """, unsafe_allow_html=True)

elif page == "Recursos":
    st.markdown('<h2 style="font-size:2rem; font-weight:800; color:#1e1b4b; margin-bottom:5px;">Recursos de orientación</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color:#64748b; margin-bottom:20px;">Herramientas para continuar explorando tus opciones.</p>', unsafe_allow_html=True)
    
    c1,c2,c3=st.columns(3)
    with c1:
        st.markdown("""
        <div class="resource-card">
            <div class="resource-icon">💬</div>
            <div class="resource-title">Chat vocacional</div>
            <div class="resource-desc">Conversa sobre tus dudas e intereses con nuestro asistente.</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Abrir chat",use_container_width=True, key="btn_chat_rec"): st.session_state.page="Chat"; st.rerun()
    with c2:
        st.markdown("""
        <div class="resource-card">
            <div class="resource-icon">🧠</div>
            <div class="resource-title">Espacio de escucha</div>
            <div class="resource-desc">Reflexiona sobre la presión y tus expectativas.</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Abrir espacio",use_container_width=True, key="btn_escucha_rec"): st.session_state.page="Escucha"; st.rerun()
    with c3:
        st.markdown("""
        <div class="resource-card">
            <div class="resource-icon">❓</div>
            <div class="resource-title">Preguntas frecuentes</div>
            <div class="resource-desc">Respuestas a dudas comunes sobre orientación.</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Ver preguntas",use_container_width=True, key="btn_faq_rec"): st.session_state.page="FAQ"; st.rerun()
            
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<h3 style="margin-top:20px; font-size:1.5rem;">🏫 Universidades de Piura</h3>', unsafe_allow_html=True)
    universidades={"Universidad Nacional de Piura (UNP)":"https://www.unp.edu.pe/","Universidad de Piura (UDEP)":"https://www.udep.edu.pe/","Universidad Privada Antenor Orrego (UPAO)":"https://upao.edu.pe/","Universidad César Vallejo (UCV)":"https://www.ucv.edu.pe/","Universidad Tecnológica del Perú (UTP)":"https://www.utp.edu.pe/"}
    for n,url in universidades.items(): st.markdown(f"- [{n}]({url})")

elif page == "FAQ":
    st.markdown('<h2 style="font-size:2rem; font-weight:800; color:#1e1b4b; margin-bottom:5px;">Preguntas frecuentes</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color:#64748b; margin-bottom:20px;">Resuelve algunas dudas iniciales.</p>', unsafe_allow_html=True)
    
    pregunta=st.selectbox("Selecciona tu pregunta",list(FAQ.keys()))
    with st.container(border=True): st.markdown("### "+pregunta); st.write(FAQ[pregunta])

# Navegación secundaria (sidebar)
with st.sidebar:
    st.markdown("## 🎓 OrientaJoven")
    st.caption("Descubre hoy tu futuro")
    menu=[("Inicio","⌂ Inicio"),("Chat","💬 Chat principal"),("Escucha","🧠 Espacio de escucha"),("Test","📝 Test vocacional"),("Carreras","📚 Explorar carreras"),("Comparar","📊 Comparar carreras"),("Recursos","🏫 Universidades y recursos"),("FAQ","❓ Preguntas frecuentes")]
    for key,label in menu:
        if st.button(label,use_container_width=True,key="side_"+key): st.session_state.page=key; st.rerun()
    st.markdown("---")
    st.caption("Proyecto académico · OrientaJoven")