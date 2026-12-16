# Clinical Assistant (prototipo local)

Asistente para **redactar borradores** de notas de ingreso y evoluciones diarias de pacientes hospitalizados, con memoria longitudinal por paciente, censo, línea de tiempo, paraclínicos, medicamentos y pendientes.

> ⚠️ **Prototipo no certificado.** No es un sistema clínico autorizado. Todo lo que produce es un **borrador** que debe revisar y validar un profesional. Esta primera versión debe usarse **solo con casos ficticios o completamente anonimizados**. Antes de usar datos reales se necesita autorización institucional, evaluación de seguridad y una política de retención aprobada (ver `docs/SEGURIDAD.md`).

---

## 1. Instalación en Windows (paso a paso)

1. **Instale Python** 3.11, 3.12 o 3.13 desde <https://www.python.org/downloads/>.
   En la primera pantalla del instalador marque **"Add python.exe to PATH"**.
2. **Descomprima** la carpeta `clinical_assistant` donde quiera (por ejemplo en `Documentos`).
3. Haga **doble clic en `INSTALAR.bat`**. Crea un entorno aislado (`.venv`), instala las dependencias y crea una base de demostración con **5 pacientes ficticios**. Solo se hace una vez.
4. Haga **doble clic en `INICIAR.bat`**. Se abre el navegador en `http://localhost:8501`.
   No cierre la ventana negra mientras use la aplicación; para salir, ciérrela.

La aplicación solo escucha en `localhost` (su propio equipo) y no queda expuesta a internet.

### IA local opcional (Ollama)

La aplicación funciona **sin IA** (modo manual con extractor por reglas). Para usar IA local:

1. Instale Ollama desde <https://ollama.com>.
2. En una terminal: `ollama pull llama3.1:8b`
3. En la app: **Configuración → Motor de IA → Ollama local**.

`INICIAR.bat` define `OLLAMA_NO_CLOUD=1` y la app **bloquea modelos "cloud"** y cualquier dirección que no sea `localhost`. La IA solo propone extracciones; lo que no esté respaldado por el texto se descarta.

La integración con la API de Anthropic existe como módulo, pero está **desactivada** y exige dos casillas explícitas (habilitar + "solo casos de prueba autorizados"). No la use con información clínica.

---

## 2. Dónde quedan los datos

Fuera de la carpeta del código:

- Windows: `%LOCALAPPDATA%\ClinicalAssistant\datos`
- Otros sistemas: `~/.clinical_assistant/datos`
- Se puede cambiar con la variable `CA_DATA_DIR` (la app se niega a guardar datos dentro de la carpeta del código).

Contiene la base SQLite, los documentos originales **cifrados**, exportaciones, copias de seguridad cifradas y la clave (`claves/app.key`). **No comparta esa carpeta.**

Para recrear la demo: `python crear_demo.py --reiniciar` (pide escribir SI).

---

## 3. Flujo de trabajo recomendado

1. **🧑‍⚕️ Mis pacientes** → elija o cree un paciente (alias anónimo, p. ej. `PAC-014`; nunca nombre ni documento).
2. **📝 Realizar ingreso** → pegue texto, cargue PDF/Word/TXT o llene el formulario → **Extraer** → revise los campos → **Generar borrador** con **su plantilla** → corrija → marque la casilla de revisión → **Validar**.
3. **🩺 Realizar evolución** → elija la fuente (A, B, C o D; D es la predeterminada) → para cada campo elija:
   - **Sin cambios (automático):** reutiliza lo último validado (los signos vitales nunca se copian; el examen físico solo si confirma que lo examinó hoy).
   - **Cambios de revista:** escriba lo nuevo de la revista/ronda.
   - **No documentado.**
   → **Comparar y analizar** (cambios, contradicciones, duplicados, tendencias, datos faltantes, fuentes) → **Generar borrador** → corrija → **Validar**.
   Solo al validar se actualizan censo, problemas, medicamentos, pendientes y línea de tiempo.
4. **📋 Censo**, **🕒 Línea de tiempo** (botón *Preparar presentación del paciente*), **🧪 Paraclínicos**, **💊 Medicamentos**, **✅ Pendientes**, **📚 Historial** (buscar, copiar, exportar Word/PDF/TXT/Excel).

## 4. Sus plantillas

La carpeta `plantillas_usuario/` trae **plantilla_ingreso.txt** y **plantilla_evolucion.txt**, derivadas de la estructura del PDF de ejemplo (solo encabezados y etiquetas; los datos de ejemplo no se usan). En **📐 Plantillas** puede importar otras (Word, TXT, MD, PDF o texto pegado), revisar el mapeo de secciones, activarlas por servicio o por paciente y ver la vista previa. Cambiar una plantilla **no altera** notas ya validadas. Lo que falta se escribe como «No documentado».

## 5. Borrar un paciente

**Mis pacientes → ficha → Gestión → Eliminar paciente y todos sus datos.** Muestra un resumen, pide escribir el alias dos veces y el PIN (Configuración). El borrado es transaccional e irreversible en la copia de trabajo del asistente. **No** borra la historia clínica oficial del hospital, y en discos SSD no se puede garantizar borrado forense (ver `docs/SEGURIDAD.md`).

## 6. Pruebas automáticas

```bat
.venv\Scripts\activate
python -m pytest -q tests
```

## 7. Estructura

```
app.py                 interfaz principal (Streamlit)
core/                  base de datos, extracción, plantillas, evolución, censo, borrado, exportación, IA
ui/pages/              una página por sección
plantillas_usuario/    sus plantillas (sin datos de pacientes)
tests/                 pruebas de los 18 criterios
docs/SEGURIDAD.md      riesgos y pendientes antes de uso institucional
INFORME.md             funciones, resultados de pruebas y limitaciones
```
