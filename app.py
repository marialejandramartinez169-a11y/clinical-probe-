"""Clinical Assistant — aplicación principal (Streamlit, solo localhost)."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import streamlit as st

st.set_page_config(page_title="Clinical Assistant", page_icon="🩺", layout="wide", initial_sidebar_state="expanded")

from ui.common import ctx, inject_css, active, theme  # noqa: E402
from ui.pages import (dashboard, pacientes, censo, ingreso, evolucion, linea_tiempo, paraclinicos, medicamentos,  # noqa: E402
                      pendientes, historial, plantillas, configuracion)
from core.services import seed_builtin_templates, install_user_templates_from_folder  # noqa: E402
from core.ai.engines import get_engine  # noqa: E402

MENU = [
    ("🏠 Dashboard", dashboard), ("🧑‍⚕️ Mis pacientes", pacientes), ("📋 Censo de pacientes", censo),
    ("📝 Realizar ingreso", ingreso), ("📈 Realizar evolución", evolucion), ("🕒 Línea de tiempo", linea_tiempo),
    ("🧪 Paraclínicos", paraclinicos), ("💊 Medicamentos", medicamentos), ("✅ Pendientes", pendientes),
    ("📚 Historial clínico", historial), ("🧩 Plantillas", plantillas), ("⚙️ Configuración", configuracion),
]


def main():
    c = ctx()
    if "boot" not in st.session_state:
        seed_builtin_templates(c)
        install_user_templates_from_folder(c)
        st.session_state["boot"] = True
        st.session_state.setdefault("theme", c.settings.theme)
    inject_css()
    with st.sidebar:
        st.markdown("## 🩺 Clinical Assistant")
        st.caption("Documentación clínica asistida · casos ficticios o anonimizados")
        labels = [m[0] for m in MENU]
        goto = st.session_state.pop("goto", None)
        if goto in labels:
            st.session_state["menu"] = goto
        choice = st.radio("Menú", labels, key="menu", label_visibility="collapsed")
        st.divider()
        dark = st.toggle("🌙 Modo oscuro", value=st.session_state.get("theme") == "oscuro")
        new_theme = "oscuro" if dark else "claro"
        if new_theme != st.session_state.get("theme"):
            st.session_state["theme"] = new_theme
            st.rerun()
        eng = get_engine(c.settings)
        st.caption(f"Motor IA: **{eng.name}** {'(local)' if eng.name in ('manual', 'ollama') else '(⚠️ externo, solo pruebas)'}")
        pid, _ = active()
        if pid:
            from core.services import list_patients
            r = next((x for x in list_patients(c) if x["patient_id"] == pid), None)
            if r:
                st.caption(f"Ficha abierta: **{r['alias']}**")
        st.markdown('<div class="ca-muted">Prototipo no certificado. Toda salida es un borrador que requiere '
                    'revisión humana. No use datos reales sin autorización institucional.</div>', unsafe_allow_html=True)
    page = dict(MENU)[choice]
    page.render(c)


main()
