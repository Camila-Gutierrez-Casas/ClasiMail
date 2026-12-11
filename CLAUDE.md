# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# ClasiMail

Aplicativo web que clasifica en categorías los correos de cuentas Microsoft (Outlook / Hotmail / Microsoft 365) con Machine Learning (TF-IDF + regresión logística), con chatbot de consulta por reglas. Proyecto de grado, Universidad de Cundinamarca, extensión Facatativá.

Stack: **FastAPI (Python 3.11+) · React (Vite, Node 18+) · PostgreSQL (Docker) · SQLAlchemy · Pydantic · scikit-learn · joblib · Microsoft Graph · Microsoft Entra ID (OAuth 2.0)**.

**Estado actual (2026-12-02):** el repo solo tiene documentación (`docs/`), `README.md` y `.claude/settings.json`. Todavía no existen `backend/`, `frontend/`, `docker-compose.yml` ni `docs/PROGRESO.md`: lo descrito en las secciones 4 y 7 es el diseño objetivo, no código existente. Crear `docs/PROGRESO.md` con la primera sección terminada.

---

## 1. Normas obligatorias (aplican a TODAS las sesiones)

### 1.1 Orquestación por modelos
Toda sesión arranca con **Opus como orquestador**. Opus piensa, define y decide; no hace trabajo mecánico que pueda delegar.

| Rol | Modelo | Responsabilidades |
|---|---|---|
| Orquestador | **Opus** | Analizar, planificar, tomar decisiones de arquitectura y diseño, partir el trabajo en tareas, revisar y aceptar/rechazar lo que entregan los agentes. |
| Escritor | **Sonnet** | Escribir código, tests, documentación y registrar el progreso (`docs/PROGRESO.md`). |
| Lector | **Haiku** | Leer archivos, documentos y diagramas, buscar en el repo y devolver contexto resumido al orquestador. |

- Delegar con la herramienta `Agent` indicando `model: "sonnet"` o `model: "haiku"`.
- Lanzar en paralelo las tareas independientes.
- Cada encargo debe ser autocontenido: archivos, objetivo y qué significa "terminado".
- Opus verifica el resultado (diff, tests) antes de darlo por bueno. El reporte de un agente no es prueba.

### 1.2 Siempre usar ponytail
Invocar la skill **`ponytail`** en toda tarea de código (escribir, corregir, refactorizar, revisar, elegir dependencias). Hacer el cambio más pequeño que resuelva la tarea por completo, sin sobreingeniería, y responder de forma que se entienda en una lectura. Para revisiones usar `ponytail-review`; para auditar el repo, `ponytail-audit`.

### 1.3 Lectura de PDFs y documentos: markitdown
- **Nunca leer un PDF directamente.** Primero convertirlo a Markdown con markitdown y leer el `.md`.
- En esta máquina el `markitdown.exe` está bloqueado por Control de aplicaciones de Windows. Usar el módulo:
  ```powershell
  & "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe" -m markitdown "docs\archivo.pdf" -o "docs\md\archivo.md"
  ```
- Los `.xlsx` no se pueden convertir con markitdown aquí (Control de aplicaciones bloquea las DLL de pandas). Convertirlos con un script de `openpyxl`.
- Las conversiones viven en `docs/md/`. Si un `.md` ya existe y el original no cambió, leer el `.md`.

### 1.4 Variables de entorno: prohibido leerlas
- Claude **no lee** variables de entorno ni archivos `.env*` (bloqueado también en `.claude/settings.json`).
- No ejecutar `env`, `printenv`, `set`, `Get-ChildItem env:` ni similares, ni imprimir secretos en logs o respuestas.
- Sí se pueden referenciar por **nombre** en el código (`settings.DATABASE_URL`) y documentar en `.env.example` sin valores reales.
- Si hace falta un valor, pedírselo a la usuaria.

### 1.5 Commit al terminar cada sección de una fase
- **Siempre** hacer commit al terminar una sección de una fase. No hace falta pedir permiso para ese commit.
- El commit debe incluir solo el trabajo de esa sección, con un mensaje en español que diga qué se terminó.
- Antes de commitear, comprobar que los tests y el lint pasan. Si fallan, arreglarlo primero o avisar a la usuaria.
- Nunca commitear directamente en `main`: trabajar en una rama de la fase.
- No hacer `push` sin que la usuaria lo pida.
- Registrar la sección terminada en `docs/PROGRESO.md` dentro del mismo commit.

### 1.6 Revisión por Opus al terminar cada tarea
- Al terminar **cada** tarea de `tasks/todo.md`, y **antes** de su commit, lanzar un agente revisor con `Agent` y `model: "opus"`, con contexto nuevo (no un fork).
- El encargo al revisor incluye: el id de la tarea, sus criterios de aceptación y verificación de `tasks/todo.md`, las secciones de `docs/SPEC.md` que cita y el diff (`git diff`). Debe:
  1. Ejecutar la verificación de la tarea (tests y lint) y comprobar uno por uno los criterios de aceptación.
  2. Comprobar que el cambio cumple la SPEC y las normas de este archivo (sin secretos, sin datos personales, sin dependencias no aprobadas).
  3. Aplicar `ponytail-review` al diff (lógica, seguridad, código sobrante).
  4. Responder **APROBADA** o **RECHAZADA**, con cada hallazgo en `archivo:línea` y su motivo.
- Si la rechaza: corregir, volver a lanzar la revisión y repetir hasta que la apruebe. Solo entonces hacer el commit.
- El revisor solo lee y ejecuta comprobaciones: no edita archivos ni hace commit.
- Anotar en la línea de `docs/PROGRESO.md` de la tarea que fue aprobada por la revisión Opus.

### 1.7 Otras normas
- Idioma: documentación, commits y mensajes de UI en español; identificadores de código en inglés (como en los diagramas).
- No copiar datos personales de `docs/` (cédulas, códigos de estudiante, correos de personas) a código, commits o documentación.
- No commitear secretos, tokens, `.env`, modelos `.joblib` grandes ni datasets con correos reales.

---

## 2. Documentación de referencia (fuente de verdad del diseño)

**`docs/SPEC.md` es la especificación aprobada y la fuente de verdad del V1** (módulos, endpoints, modelo de datos, criterios de aceptación, pruebas y decisiones). Ante cualquier duda, prima sobre los documentos de abajo. Cambios: con una delta spec `docs/SPEC-<cambio>.md`.

Para el resto, leer siempre la versión `.md` en `docs/md/` (delegar a Haiku).

| Documento | Para qué sirve |
|---|---|
| `docs/md/REQUERIMIENTOS_IEEE.md` | RF01–RF10, requisitos no funcionales, actores y restricciones. |
| `docs/md/LIBRO_DE_GRADO.md` | Documento más completo: arquitectura, ML, flujos, metodología y pruebas. |
| `docs/md/Product_Backlog_y_HU.md` | Historias de usuario HU01–HU10 con prioridad y sprint. |
| `docs/md/Manual_de_instalación.md` | Instalación, registro de app en Azure y redirect URI. |
| `docs/md/Manual_de_usuario.md` | Pantallas y flujo por rol. |
| `docs/md/IEEE_-_Articulo_Cientifico.md` | Resumen académico. Sus métricas (98.88 %, SVC, Random Forest) **no** son del clasificador de correos. |
| `docs/md/MCTr008_V11_Consulta_1_1.md` | Propuesta de investigación, versión más reciente. Prima sobre `MCTr008_V11_Consulta.md`. |
| `docs/md/ADOF006.md` | Radicación del proyecto (alcance y cronograma). |
| `docs/md/INFORME_DE_LAS_PRUEBAS…SONARQUBE.md` | Resultados de SonarCloud. |
| `docs/DIAGRAMAS/` | MER, clases, casos de uso, actividades y secuencia (imágenes). |

Implementación previa de referencia: `github.com/CamilaGutierrezCasas-ing/Proyecto_Grado-ClasificadorDeCorreosElectronicosA-aniendoChatbot`.

---

## 3. Decisiones de diseño (vigentes)

Los documentos se contradicen en varios puntos. Estas son las decisiones adoptadas, aprobadas por la usuaria el 2026-12-02. Cambiarlas solo con aprobación de la usuaria y registrarlas aquí.

| Tema | Decisión | Motivo / fuente |
|---|---|---|
| Categorías | `trabajo`, `educacion`, `urgente`, `salud`, `spam`, `otros` (6, fijas) | MCTr008 v1_1 (más reciente), artículo y manual. "Estudiante" y "Personal" quedan descartadas. |
| Cuentas Microsoft por usuario | De 1 a **3** | HU02 y alcance de requerimientos. |
| Login de la app | Usuario propio (correo + contraseña con hash) + JWT HS256 | MER, manual y casos de uso. OAuth de Microsoft **solo** para vincular cuentas de correo (aunque HU01 diga "iniciar sesión con Microsoft"). |
| Scopes de Graph | `Mail.Read`, `User.Read`, `offline_access` | Manual de instalación. |
| Tokens Microsoft | Cifrados en BD, con refresh token | RNF de seguridad. El MER guarda `access_token` en texto plano: no repetirlo. |
| Umbral de confianza | `confidence < 0.30` ⇒ categoría `otros` | Diagrama de actividades de sincronización. |
| Python | 3.11+ | Requerimientos. El manual dice 3.10, pero prima el requisito. |
| Reentrenamiento | Manual, solo rol `admin` | Libro y diagramas. |

---

## 4. Arquitectura

```
React (Vite :5173) ──HTTP/JSON──> FastAPI (:8000, prefijo /api/v1) ──> PostgreSQL (Docker)
                                        │
                                        ├──> Microsoft Graph (OAuth 2.0 / Entra ID)
                                        └──> Classifier (TF-IDF + LogisticRegression, .joblib)
```

### Capas del backend (según diagramas de clases)
- **endpoints/routers**: HTTP, validación y dependencias de auth/rol.
- **services**
  - `EmailService`: `create_classified_email`, `list_user_emails`, `list_user_emails_by_account`, `list_user_emails_by_category`, `get_user_email_by_id`, `update_email_category`, `sync_emails_from_microsoft_account`, `get_advanced_statistics`, `get_global_advanced_statistics`, `chatbot_email_query`.
  - `MicrosoftGraphService`: `get_account_messages`.
  - `ModelTrainingService`: `load_csv_dataset`, `load_db_dataset`, `retrain_model_from_all_sources`.
- **ml**: `Classifier`: `preprocess_text`, `classify_email`, `load_model_and_vectorizer`, `ensure_model_artifacts`.
- **models** (SQLAlchemy) y **schemas** (Pydantic).

### Modelo de datos
- `roles`: `id`, `name` (`admin`, `secretaria`, `usuario`).
- `users`: `id`, `email`, `password_hash`, `role_id` → roles.
- `linked_accounts`: `id`, `user_id` → users, `account_email`, tokens cifrados, `is_active`.
- `emails`: `id`, `owner_user_id` → users, `linked_account_id` → linked_accounts, `graph_message_id`, `subject`, `body`, `sender`, `source_account`, `original_category`, `predicted_category`, `confidence`, `was_corrected`, `is_synced_from_microsoft`, `received_at`.
  - Único `(linked_account_id, graph_message_id)` para evitar duplicados.

### Schemas Pydantic
`EmailClassifyIn`, `EmailOut`, `EmailClassifyResponse` (con `model_version`), `EmailCategoryUpdate`, `EmailChatbotQuery`, `EmailChatbotResponse` (`intent`, `applied_filters`, `total_results`, `summary`, `emails`).

### Endpoints conocidos (bajo `/api/v1`)
- `POST /emails/sync/{account_id}`: sincroniza, deduplica por `graph_message_id`, clasifica solo los nuevos y devuelve cuántos se sincronizaron.
- `PUT /emails/{email_id}/category`: corrección manual. Actualiza `predicted_category`, conserva `original_category` y marca `was_corrected = true`.
- `POST /admin/retrain-model`: solo `admin`. CSV base + correos de BD (sin vacíos ni demo), valida mínimo de datos, split train/test, TF-IDF, LogisticRegression, accuracy y guarda `.joblib`.
- `GET /microsoft/callback`: redirect URI de OAuth (`http://localhost:8000/api/v1/microsoft/callback` en desarrollo).
- Por definir: auth (registro/login), inicio de OAuth, listado/filtros de correos, métricas, chatbot y revocación.

---

## 5. Funcionalidad por rol

- **Usuario**: registrarse, iniciar sesión, vincular/desvincular cuentas Microsoft (máx. 3), sincronizar por fecha o rango, ver correos en carpetas virtuales por categoría con filtros (fecha, remitente, categoría, cuenta, adjuntos), ver detalle, corregir categoría, chatbot, cerrar sesión y revocar acceso.
- **Secretaria**: métricas avanzadas, distribución por categoría, correos por cuenta y por usuario, matriz de confusión y monitoreo de correcciones. Sin reentrenamiento.
- **Admin**: lo de secretaria + reentrenar el modelo y estado del sistema (confianza promedio, correos de baja confianza, % de corrección).
- Las cuentas admin y secretaria se crean desde el backend (seed), sin registro público.

**Chatbot (por reglas, sin LLM)**: pasa la consulta a minúsculas, detecta intención y filtros (categoría, remitente, fechas, adjuntos, texto libre en asunto/cuerpo), busca en BD y devuelve los correos + un resumen. Si no hay resultados, lo dice.

**Logs (HU09/RF09)**: registrar cada sincronización (ok/error) y cada comando del chatbot.

---

## 6. Requisitos no funcionales clave
- Clasificar un lote piloto estándar en ≤ 1 minuto.
- Estable desde bandejas pequeñas hasta miles de correos (paginar Graph y listados).
- Responsive (PC, tablet, móvil), Chrome/Edge, sin animaciones pesadas.
- Modular: añadir categorías o cambiar de algoritmo sin reestructurar.
- Seguridad: HTTPS en producción, permisos mínimos de Graph, nunca guardar contraseñas de Microsoft, JWT con expiración.
- Calidad: pasar el Quality Gate de SonarCloud. Pruebas automatizadas con pytest (backend) y Vitest (frontend), algo que el proyecto anterior no tenía.
- Métricas del modelo: accuracy, precision, recall, F1 y matriz de confusión (HU08).

---

## 7. Comandos (previstos; verificar y actualizar al crear el código)

```powershell
# Backend
# El Control de aplicaciones bloquea los .exe que pip crea en venv\Scripts (uvicorn, pytest, alembic):
# usar siempre "python -m". ruff.exe sí funciona.
cd backend; python -m venv venv; .\venv\Scripts\activate; python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8000
python -m pytest                        # todos los tests (-rs muestra los saltados por falta de BD)
python -m pytest tests/test_x.py::test_y   # un solo test
python -m alembic upgrade head          # migraciones (necesita la BD arriba)

# Frontend
cd frontend; npm install; npm run dev
npx vitest run                          # todos los tests
npx vitest run src/x.test.jsx -t "nombre"   # un solo test

# Base de datos
docker compose up -d db
```

Lint: `ruff check .` (desde `backend/`); el frontend usará `npm run lint` (ESLint). Actualizar esta sección cuando cambie la estructura real del repo.

---

## 8. Progreso
El estado del trabajo se registra en `docs/PROGRESO.md` (lo mantiene Sonnet): tareas hechas, en curso, decisiones y pendientes.
