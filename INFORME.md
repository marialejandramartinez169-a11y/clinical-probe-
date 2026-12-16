# Informe de entrega – Clinical Assistant v0.1 (prototipo)

Fecha: 2026-12-16 · Entorno de construcción y pruebas: Linux, Python 3.13, Streamlit 1.68. **No se probó en un equipo Windows real** (los `.bat` se escribieron para Windows pero no se ejecutaron allí).

## Resultado de pruebas automáticas

`python -m pytest -q tests` → **36 pruebas superadas, 0 fallidas** (12,8 s).
Incluye las 18 pruebas de criterios (más 02b PDF real del usuario, 16 ×2 plantillas, 16b, 16c) y 6 pruebas de interfaz (cada sección carga, modo oscuro, flujo de evolución completo desde la UI con Streamlit AppTest). Además se verificó que el servidor arranca y responde en `http://localhost:8599/_stcore/health` → `ok`.

| # | Criterio | Prueba | Estado |
|---|---|---|---|
| 1 | Creación de ingreso | test_01 | ✅ |
| 2 | Extracción de documentos (TXT/DOCX/PDF + PDF real del usuario) | test_02, test_02b | ✅ |
| 3 | Evolución con ingreso y última evolución | test_03 | ✅ |
| 4 | Evolución con ingreso y censo | test_04 | ✅ |
| 5 | Incorporación de información nueva | test_05 | ✅ |
| 6 | Actualización del censo | test_06 | ✅ |
| 7 | Actualización de la línea de tiempo | test_07 | ✅ |
| 8 | Conservación de evoluciones anteriores | test_08 | ✅ |
| 9 | Persistencia tras cerrar y abrir | test_09 | ✅ |
| 10 | Separación completa entre pacientes | test_10 | ✅ |
| 11 | Detección de contradicciones | test_11 | ✅ |
| 12 | Prevención de duplicados | test_12 | ✅ |
| 13 | Información no documentada | test_13 | ✅ |
| 14 | Exportación (Word, PDF, TXT, Excel) | test_14 | ✅ |
| 15 | Funcionamiento manual sin IA | test_15 | ✅ |
| 16 | Plantillas: orden y encabezados exactos, ejemplos no se vuelven datos, versiones no alteran notas validadas | test_16, 16b, 16c | ✅ |
| 17 | Aislamiento con misma cama en momentos distintos | test_17 | ✅ |
| 18 | Eliminación verificable (incluye restaurar copia sin resucitar) | test_18 | ✅ |

## Funciones entregadas
- Dashboard, Mis pacientes (tarjetas, ficha, reingreso, archivar, eliminar), Censo (importar Excel/CSV con vista previa y bloqueo de filas ambiguas, exportar, filtros, traslados/egresos), Realizar ingreso, Realizar evolución (fuentes A–D, modos *Sin cambios* / *Cambios de revista* / *No documentado* por campo, comparación y análisis previo), Línea de tiempo (+ presentación del paciente), Paraclínicos (tablas y gráficas por unidad), Medicamentos, Pendientes, Historial (búsqueda, copiar, exportar), Plantillas (importar, mapear, versiones, 8 especialidades), Configuración (motor de IA, PIN, copias de seguridad cifradas).
- Plantillas del usuario derivadas del PDF de ejemplo, activas en la demo.
- 5 pacientes ficticios (DEMO-001 a DEMO-005), incluido un caso con la misma cama en momentos distintos y un censo con contradicciones.

## Autoevaluación (0–10, con evidencia)

| Dimensión | Nota | Evidencia / motivo de no ser 10 |
|---|---|---|
| Fidelidad a las plantillas del usuario | 9 | test_16; render del PDF de ejemplo reproduce encabezados/orden. Plantillas con formatos muy distintos pueden requerir ajustar el mapeo a mano. |
| Seguridad clínica (no inventar, borradores) | 9 | test_13, test_16b, guardas en `validate_note`. Depende de la revisión humana. |
| Aislamiento entre pacientes | 9 | test_10, test_17, guardia `before_flush`. |
| Memoria longitudinal | 9 | test_03–05, 08, 09. |
| Detección de contradicciones/duplicados | 8 | test_11, test_12. Detecta por reglas (sexo, edad, cama, dx, medicamentos, unidades); no entiende contradicciones semánticas complejas. |
| Extracción de documentos | 7 | test_02/02b. Extractor por reglas afinado al formato del PDF; formatos libres muy distintos extraen menos. Ollama no se probó con un modelo real en este entorno. |
| Interfaz y estética | 8 | Pruebas de UI; diseño claro/oscuro. No se revisó visualmente en un navegador Windows real. |
| Privacidad y borrado | 8 | test_18; ver riesgos en `docs/SEGURIDAD.md` (clave junto a los datos, metadatos sin cifrar, SSD). |
| Instalación para principiantes | 7 | `INSTALAR.bat`/`INICIAR.bat` + README; no ejecutados en Windows real. |
| Pruebas automatizadas | 9 | 36/36. |

Promedio honesto ≈ **8,3/10**. No se alcanza ≥ 9 en todas las dimensiones; los puntos débiles están arriba.

## Limitaciones y pendientes
1. Probar `INSTALAR.bat`/`INICIAR.bat` en Windows y revisar la interfaz en su navegador.
2. Probar Ollama con un modelo local real y medir calidad de extracción.
3. Proteger la clave de cifrado (DPAPI/contraseña) y cifrar la base completa (SQLCipher/BitLocker).
4. Usuarios y roles si se usa en un equipo compartido.
5. OCR para PDF escaneados (hoy solo PDF con texto).
6. Aprendizaje de estilo: hoy son reglas explícitas de reemplazo que el usuario crea al corregir; no hay aprendizaje automático.
7. Ver `docs/SEGURIDAD.md` antes de cualquier uso con datos reales.
