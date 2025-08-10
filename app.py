
import streamlit as st

# Base de datos de enfermedades y síntomas
enfermedades = {
    "Gripe": ["fiebre", "tos", "dolor de garganta", "congestion nasal", "dolor de cabeza", "fatiga"],
    "Covid-19": ["fiebre", "tos seca", "cansancio", "perdida del olfato", "perdida del gusto", "dificultad para respirar"],
    "Dengue": ["fiebre alta", "dolor detras de los ojos", "dolor muscular", "dolor articular", "erupcion cutanea"],
    "Anemia": ["cansancio", "palidez", "mareos", "falta de aire", "latidos rapidos"],
    "Diabetes": ["sed excesiva", "hambre excesiva", "orinar frecuente", "perdida de peso", "cansancio"],
    "Asma": ["dificultad para respirar", "silbidos al respirar", "opresion en el pecho", "tos nocturna"],
    "Migraña": ["dolor de cabeza intenso", "nauseas", "vomitos", "sensibilidad a la luz", "sensibilidad al sonido"]
}

st.title("🩺 Diagnóstico Médico Basado en Síntomas")
st.write("Selecciona tus síntomas y obtén un posible diagnóstico.")

# Ingreso de síntomas
sintomas_usuario = st.multiselect("Selecciona tus síntomas", 
    sorted({s for lista in enfermedades.values() for s in lista}))

if st.button("Diagnosticar"):
    if sintomas_usuario:
        posibles = []
        for enfermedad, sintomas in enfermedades.items():
            coincidencias = len(set(sintomas_usuario) & set(sintomas))
            if coincidencias >= 2:  # mínimo 2 coincidencias para sugerir
                posibles.append((enfermedad, coincidencias))

        if posibles:
            posibles.sort(key=lambda x: x[1], reverse=True)
            st.subheader("📋 Posibles Diagnósticos:")
            for enf, match in posibles:
                st.write(f"**{enf}** - Coincidencia de síntomas: {match}")
        else:
            st.warning("⚠ No se encontró una enfermedad con los síntomas indicados.")
    else:
        st.error("Por favor, selecciona al menos un síntoma.")
