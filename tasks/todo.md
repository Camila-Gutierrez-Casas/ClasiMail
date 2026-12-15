# Lista de tareas: ClasiMail V1

Spec de origen: docs/SPEC.md. Plan: tasks/plan.md. Una tarea = una sección de CLAUDE.md §1.5 = un commit en la rama de su fase.
Comandos de backend desde `backend/`; de frontend desde `frontend/`.

## Fase 0 — Especificación

Hecho: docs/SPEC.md aprobada (2026-12-02).

---

## Fase 1 — Fundaciones (rama `feat/fase-01-fundaciones`)

## T01: Spike de dependencias en Windows
**Fase:** 1 · **Tamaño:** S · **Depende de:** Ninguna · **Spec:** §8
**Descripción:** Crear el venv con Python 3.11+ (3.12 disponible) y un `requirements.txt` con todo el backend de SPEC §8 (FastAPI, SQLAlchemy 2, Alembic, Pydantic v2, psycopg, scikit-learn, joblib, httpx, PyJWT, bcrypt, cryptography, python-dotenv, pytest, pytest-cov, ruff). Un test importa cada librería y entrena una `LogisticRegression` mínima. El Control de aplicaciones de Windows ya bloqueó las DLL de pandas; este spike detecta pronto cualquier otro bloqueo.
**Criterios de aceptación:**
- [x] `pip install -r requirements.txt` termina sin errores en el venv.
- [x] Todas las librerías de SPEC §8 se importan sin que Windows bloquee ninguna DLL.
- [x] Una `LogisticRegression` con `TfidfVectorizer` se entrena y predice sobre datos mínimos.
- [x] (No aplica: nada se bloqueó.) Si algo se bloquea: queda documentado en `docs/PROGRESO.md` y se decide pasar el backend a Docker (servicio `api`).
**Verificación:**
- [x] `pytest tests/test_imports.py`
- [x] `ruff check .`
- [x] Comprobación manual: `python -c "import sklearn, psycopg, bcrypt, cryptography"` sin errores.
**Archivos probables:** `backend/requirements.txt`, `backend/tests/test_imports.py`

## T02: Esqueleto backend
**Fase:** 1 · **Tamaño:** M · **Depende de:** T01 · **Spec:** §3 (preámbulo), §7 (CORS), §9, §10
**Descripción:** `app/main.py` con `GET /api/v1/health`, CORS solo al origen de `FRONTEND_URL`, y `app/config.py`. Decisión de configuración: `os.environ` con un `dataclass` pequeño y los nombres de SPEC §9; `python-dotenv` carga el `.env` único de la raíz del repo (`load_dotenv(find_dotenv())`), que también usa Docker Compose. `pyproject.toml` con ruff y pytest; `.env.example` en la raíz solo con nombres; `.gitignore` en la raíz (no existe todavía).
**Criterios de aceptación:**
- [x] `GET /api/v1/health` devuelve 200 con `{"status": "ok"}`.
- [x] CORS permite solo el origen de `FRONTEND_URL` (SPEC §7: test de cabeceras).
- [x] `.env.example` (raíz) lista todos los nombres de SPEC §9 sin valores reales; los tests no dependen de un `.env` real (fijan sus propios valores de prueba).
- [x] `.gitignore` excluye `venv/`, `node_modules/`, `.env` y `.env.*` (salvo `.env.example`), `__pycache__/`, `backend/app/ml/artifacts/`, `dist/` y `.coverage`.
**Verificación:**
- [x] `pytest tests/test_health.py`
- [x] `ruff check .`
- [x] Comprobación manual: `uvicorn app.main:app --port 8000` y abrir `/api/v1/health`.
**Archivos probables:** `backend/app/main.py`, `backend/app/config.py`, `backend/pyproject.toml`, `.env.example`, `.gitignore`, `backend/tests/test_health.py`

## T03: Base de datos
**Fase:** 1 · **Tamaño:** M · **Depende de:** T02 · **Spec:** §8, §13
**Descripción:** `docker-compose.yml` con el servicio `db` (PostgreSQL 16, credenciales `POSTGRES_*` del `.env` raíz), `app/db.py` (engine, `SessionLocal`, `get_db`, `Base`), Alembic inicializado (lee `DATABASE_URL` de `config.py`) y `tests/conftest.py` que usa la base `clasimail_test` (misma URL que `DATABASE_URL` cambiando el nombre de la base; se crea si no existe) con transacción y rollback por test.
**Criterios de aceptación:**
- [x] `docker compose up -d db` levanta PostgreSQL 16.
- [x] `alembic upgrade head` corre sin errores (aún sin tablas).
- [x] La fixture de BD aísla cada test con rollback (un dato creado en un test no se ve en el siguiente).
- [x] `get_db` entrega una sesión y la cierra.
**Verificación:**
- [x] `pytest tests/test_db.py`
- [x] `ruff check .`
- [x] Comprobación manual: `docker compose up -d db` y `alembic upgrade head`.
**Archivos probables:** `docker-compose.yml`, `backend/app/db.py`, `backend/alembic.ini`, `backend/tests/conftest.py`, `backend/tests/test_db.py`

## T04: Esqueleto frontend
**Fase:** 1 · **Tamaño:** M · **Depende de:** T02 · **Spec:** §6, §8, §10
**Descripción:** Vite + React + React Router en `frontend/`, `src/api/client.js` (fetch con `VITE_API_URL`, por defecto `http://localhost:8000/api/v1`, y token de `sessionStorage`), ESLint, Vitest + Testing Library y una página que muestra el estado de `/health` con su test (API simulada).
**Criterios de aceptación:**
- [x] `npm run dev` sirve la app en :5173 y muestra el estado de `/health`.
- [x] `client.js` toma la URL de `VITE_API_URL` y añade `Authorization: Bearer` si hay token.
- [x] La página muestra un mensaje en español si la API falla.
- [x] `npm run lint` y `npm run test` pasan.
**Verificación:**
- [x] `npx vitest run src/pages/Health.test.jsx`
- [x] `npm run lint`
- [x] Comprobación manual: con el backend arriba, la página muestra "ok".
**Archivos probables:** `frontend/package.json`, `frontend/src/api/client.js`, `frontend/src/pages/Health.jsx`, `frontend/src/pages/Health.test.jsx`, `frontend/src/App.jsx`

## ✔ Checkpoint fase 1: Fundaciones (en verde, 2026-12-10)
- [x] Todos los tests y lint pasan
- [x] Backend y frontend arrancan y `/health` responde desde la página
- [x] Revisión con la usuaria antes de seguir (2026-12-10)

---

## Fase 2 — auth (rama `feat/fase-02-auth`)

## T05: Modelos roles y users, migración y seed
**Fase:** 2 · **Tamaño:** M · **Depende de:** T03 · **Spec:** §3.1, §4
**Descripción:** Modelos SQLAlchemy `Role` y `User` con las columnas de SPEC §4, migración Alembic y `python -m app.seed`, que crea los 3 roles, el admin y la secretaria desde `SEED_*` (SPEC §9).
**Criterios de aceptación:**
- [x] `python -m app.seed` crea admin y secretaria una sola vez (idempotente) y no imprime contraseñas (SPEC §3.1).
- [x] La tabla `roles` queda con `admin`, `secretaria` y `usuario`.
- [x] `users.email` es único y se guarda en minúsculas.
- [x] `alembic upgrade head` y `alembic downgrade -1` funcionan.
**Verificación:**
- [x] `pytest tests/test_seed.py`
- [x] `ruff check .`
- [ ] Comprobación manual: ejecutar el seed dos veces y contar filas en `users`. (Pendiente: faltan las variables `SEED_*` en el `.env`; cubierto por los tests de idempotencia.)
**Archivos probables:** `backend/app/models/user.py`, `backend/app/seed.py`, `backend/alembic/versions/<rev>_users.py`, `backend/tests/test_seed.py`

## T06: POST /auth/register
**Fase:** 2 · **Tamaño:** S · **Depende de:** T05 · **Spec:** §3.1, §5
**Descripción:** Endpoint de registro con `RegisterIn`, hash bcrypt, correo en minúsculas y rol `usuario`. Router delgado y `AuthService` en services.
**Criterios de aceptación:**
- [x] Registro válido crea un usuario con rol `usuario` y devuelve 201 (SPEC §3.1).
- [x] Registro con email ya existente, en cualquier capitalización, devuelve 409.
- [x] Registro con contraseña de menos de 8 caracteres devuelve 422.
- [x] `password_hash` en BD no es la contraseña en claro.
**Verificación:**
- [x] `pytest tests/test_auth_register.py`
- [x] `ruff check .`
**Archivos probables:** `backend/app/routers/auth.py`, `backend/app/services/auth_service.py`, `backend/app/schemas/auth.py`, `backend/tests/test_auth_register.py`

## T07: Login, /auth/me y dependencias de rol
**Fase:** 2 · **Tamaño:** M · **Depende de:** T06 · **Spec:** §3.1, §5
**Descripción:** `POST /auth/login` con JWT HS256 (60 min, claims `sub` y `role`), `GET /auth/me`, y las dependencias `get_current_user` y `require_role`.
**Criterios de aceptación:**
- [x] Login correcto devuelve un JWT cuyo `sub` y `role` coinciden con el usuario (SPEC §3.1).
- [x] Correo inexistente y contraseña errónea devuelven el mismo 401 y el mismo mensaje.
- [x] Un token expirado o manipulado devuelve 401.
- [x] Un `usuario` que llama a una ruta de `require_role("admin")` recibe 403.
**Verificación:**
- [x] `pytest tests/test_auth_login.py`
- [x] `ruff check .`
**Archivos probables:** `backend/app/routers/auth.py`, `backend/app/services/auth_service.py`, `backend/app/deps.py`, `backend/tests/test_auth_login.py`

## T08: Frontend Registro, Login y rutas por rol
**Fase:** 2 · **Tamaño:** M · **Depende de:** T07, T04 · **Spec:** §6
**Descripción:** Páginas Registro y Login, token en `sessionStorage`, rutas protegidas por rol, dashboards vacíos por rol (usuario, secretaria, admin) y logout. Un rol sin permiso es redirigido a su dashboard.
**Criterios de aceptación:**
- [x] Registro envía `full_name`, email y contraseña y muestra errores 409/422 en español.
- [x] Login redirige según el `role` recibido.
- [x] Una ruta de otro rol redirige al dashboard propio (SPEC §6).
- [x] Logout borra el token y vuelve a Login.
**Verificación:**
- [x] `npx vitest run src/pages/Login.test.jsx src/pages/Register.test.jsx`
- [x] `npm run lint`
- [x] Comprobación manual: registrarse, entrar y salir.
**Archivos probables:** `frontend/src/pages/Login.jsx`, `frontend/src/pages/Register.jsx`, `frontend/src/components/ProtectedRoute.jsx`, `frontend/src/pages/Login.test.jsx`, `frontend/src/pages/Register.test.jsx`, y los placeholders `UserDashboard.jsx`, `SecretariaDashboard.jsx`, `AdminDashboard.jsx` en `frontend/src/pages/` (los rellenan T16, T33 y T34)

## ✔ Checkpoint fase 2: auth (en verde, 2026-12-10)
- [x] Todos los tests y lint pasan
- [x] Registrarse e iniciar sesión desde la UI; admin y secretaria del seed entran a su dashboard (probado con cuentas de prueba temporales; falta repetirlo con las `SEED_*` reales)
- [ ] Revisión con la usuaria antes de seguir

---

## Fase 3 — classifier (rama `feat/fase-03-classifier`)

## T09: Dataset sintético, categorías y GET /categories
**Fase:** 3 · **Tamaño:** S · **Depende de:** T02, T07 (el endpoint exige JWT) · **Spec:** §3.2, §18 punto 1
**Descripción:** `backend/data/base_dataset.csv` (`subject, body, category`) sintético en español, sin datos reales, con al menos 30 ejemplos variados por categoría. Constante única de categorías en `app/ml/categories.py` y `GET /categories`.
**Criterios de aceptación:**
- [x] El CSV tiene al menos 30 filas por cada una de las 6 categorías y ninguna fila vacía.
- [x] El CSV no contiene correos, nombres ni datos reales.
- [x] `GET /categories` devuelve las 6 categorías desde la constante única (SPEC §3.2).
- [x] Sin token, `GET /categories` devuelve 401.
**Verificación:**
- [x] `pytest tests/test_categories.py tests/test_dataset.py`
- [x] `ruff check .`
**Archivos probables:** `backend/data/base_dataset.csv`, `backend/app/ml/categories.py`, `backend/app/routers/categories.py`, `backend/tests/test_categories.py`, `backend/tests/test_dataset.py`

## T10: preprocess_text
**Fase:** 3 · **Tamaño:** S · **Depende de:** T02 · **Spec:** §3.2
**Descripción:** `preprocess_text` con minúsculas, sin HTML, URLs, correos, números, signos ni tildes, y con stopwords en español de lista propia (sin NLTK).
**Criterios de aceptación:**
- [x] Elimina HTML, URLs, correos, números, signos y tildes, y es idempotente (SPEC §3.2).
- [x] `preprocess_text("")` devuelve cadena vacía sin error.
- [x] Quita las stopwords de la lista propia.
- [x] No importa NLTK.
**Verificación:**
- [x] `pytest tests/test_preprocess.py`
- [x] `ruff check .`
**Archivos probables:** `backend/app/ml/preprocess.py`, `backend/app/ml/stopwords_es.py`, `backend/tests/test_preprocess.py`

## T11: Classifier
**Fase:** 3 · **Tamaño:** M · **Depende de:** T09, T10 · **Spec:** §3.2
**Descripción:** `Classifier`: entrena desde CSV (TF-IDF + `LogisticRegression`), guarda `model.joblib`, `vectorizer.joblib` y `metrics.json` en `backend/app/ml/artifacts/` (fuera de git), `load_model_and_vectorizer`, `ensure_model_artifacts`, `classify_email` con umbral 0.30 y carga al arrancar en `lifespan`. El directorio de artefactos y el CSV se reciben por parámetro (por defecto los de SPEC §3.2), para que los tests usen `tmp_path` y nunca pisen los artefactos reales. Se prueba con un fixture mínimo. Anotar en `docs/PROGRESO.md` la accuracy obtenida con el CSV base.
**Criterios de aceptación:**
- [x] `classify_email` devuelve una categoría de las 6 y una confianza en [0, 1].
- [x] Con confianza < 0.30 devuelve `otros`; con 0.30 exacto conserva la predicha (SPEC §3.2).
- [x] Sin artefactos, `ensure_model_artifacts()` los crea desde el CSV; con artefactos, no reentrena.
- [x] `model_version` tiene formato `YYYYMMDDTHHMMSS`.
**Verificación:**
- [x] `pytest tests/test_classifier.py`
- [x] `ruff check .`
- [x] Comprobación manual: arrancar la app y ver que crea `artifacts/`; `git status` no los muestra (los excluye el `.gitignore` raíz de T02).
**Archivos probables:** `backend/app/ml/classifier.py`, `backend/app/main.py`, `backend/tests/test_classifier.py`, `backend/tests/fixtures/mini_dataset.csv`

## T12: Modelo emails y POST /emails/classify
**Fase:** 3 · **Tamaño:** M · **Depende de:** T11, T07, T03 · **Spec:** §3.5, §4, §5
**Descripción:** Modelo `Email` con todas las columnas e índices de SPEC §4 (incluidos el único `(linked_account_id, graph_message_id)` y los dos índices), migración, y `POST /emails/classify` que guarda el correo demo. `linked_account_id` es entero nulo sin FK hasta T13 (la FK se añade en la migración de T13).
**Criterios de aceptación:**
- [x] `classify` guarda el correo demo con `linked_account_id = null` e `is_synced_from_microsoft = false`, y devuelve `model_version` (SPEC §3.5).
- [x] `original_category = predicted_category` y `was_corrected = false` al crearlo.
- [x] Los índices `(owner_user_id, predicted_category)` y `(owner_user_id, received_at)` existen.
- [x] Sin token devuelve 401.
**Verificación:**
- [x] `pytest tests/test_emails_classify.py`
- [x] `ruff check .`
**Archivos probables:** `backend/app/models/email.py`, `backend/app/schemas/email.py` (`EmailClassifyIn`, `EmailOut`, `EmailClassifyResponse`), `backend/app/services/email_service.py`, `backend/app/routers/emails.py`, `backend/alembic/versions/<rev>_emails.py`, `backend/tests/test_emails_classify.py`

## ✔ Checkpoint fase 3: classifier (en verde, 2026-12-13)
- [x] Todos los tests y lint pasan
- [x] Clasificar un texto por la API devuelve categoría, confianza y `model_version`
- [ ] Revisión con la usuaria antes de seguir

---

## Fase 4 — accounts (rama `feat/fase-04-accounts`)

## T13: Modelo linked_accounts y cifrado Fernet
**Fase:** 4 · **Tamaño:** S · **Depende de:** T05, T03 · **Spec:** §3.3, §4
**Descripción:** Modelo `LinkedAccount` con único `(user_id, account_email)`, migración (incluye la FK de `emails.linked_account_id`) y funciones `encrypt`/`decrypt` con Fernet y `TOKEN_ENCRYPTION_KEY`.
**Criterios de aceptación:**
- [ ] `decrypt(encrypt(x)) == x` y el valor cifrado no es el token en claro (SPEC §3.3).
- [ ] No se puede crear dos veces `(user_id, account_email)`.
- [ ] La migración sube y baja sin errores.
- [ ] Una clave inválida lanza un error claro, sin imprimirla.
**Verificación:**
- [ ] `pytest tests/test_crypto.py tests/test_linked_account_model.py`
- [ ] `ruff check .`
**Archivos probables:** `backend/app/models/linked_account.py`, `backend/app/services/crypto.py`, `backend/alembic/versions/<rev>_linked_accounts.py`, `backend/tests/test_crypto.py`, `backend/tests/test_linked_account_model.py`

## T14: MicrosoftGraphService (OAuth)
**Fase:** 4 · **Tamaño:** M · **Depende de:** T02 · **Spec:** §3.3, §8, §13
**Descripción:** Servicio con `httpx` (sin MSAL): `build_authorization_url` (tenant `common`, scopes `Mail.Read User.Read offline_access`, `state` JWT corto firmado con `user_id`), `exchange_code`, `refresh_token` y `get_me`. Probado con `httpx.MockTransport`.
**Criterios de aceptación:**
- [ ] La URL lleva los 3 scopes exactos, el `state` firmado y la redirect URI configurada (SPEC §3.3).
- [ ] `exchange_code` y `refresh_token` devuelven access token, refresh token y expiración a partir de la respuesta simulada.
- [ ] `get_me` devuelve el correo de la cuenta.
- [ ] Un error HTTP de Microsoft se convierte en una excepción propia (luego 502).
**Verificación:**
- [ ] `pytest tests/test_graph_oauth.py`
- [ ] `ruff check .`
**Archivos probables:** `backend/app/services/microsoft_graph.py`, `backend/tests/test_graph_oauth.py`

## T15: Endpoints de cuentas
**Fase:** 4 · **Tamaño:** M · **Depende de:** T13, T14, T07 · **Spec:** §3.3
**Descripción:** `GET /microsoft/connect`, `GET /microsoft/callback` (sin JWT, redirige a `/usuario?linked=ok|error`; ver `docs/SPEC-callback-usuario.md`), `GET /accounts` y `DELETE /accounts/{id}`. Límite de 3 cuentas activas, reactivación, revocación, refresh automático y desactivación si el refresh falla. Tests con fake de `MicrosoftGraphService` vía `dependency_overrides`.
**Criterios de aceptación:**
- [ ] Callback con `state` inválido o expirado redirige con `linked=error` y no crea nada; el válido guarda tokens cifrados.
- [ ] Vincular una cuarta cuenta activa devuelve 409; vincular de nuevo la misma la reactiva sin fila nueva.
- [ ] `DELETE` de cuenta ajena devuelve 404; el propio deja `is_active = false`, tokens vacíos y conserva sus correos.
- [ ] Con token expirado se refresca y guarda; si el refresh falla, la cuenta queda inactiva.
**Verificación:**
- [ ] `pytest tests/test_accounts.py`
- [ ] `ruff check .`
**Archivos probables:** `backend/app/routers/microsoft.py`, `backend/app/routers/accounts.py`, `backend/app/services/account_service.py`, `backend/app/schemas/account.py`, `backend/tests/test_accounts.py`, `backend/tests/fakes.py` (fake de `MicrosoftGraphService`; T19 lo amplía)

## T16: Frontend panel de cuentas
**Fase:** 4 · **Tamaño:** M · **Depende de:** T15, T08 · **Spec:** §6, §3.3
**Descripción:** Panel en el dashboard del usuario: botón conectar (pide `authorization_url` y redirige), lista de cuentas, desvincular y mensaje según `linked=ok|error`. Nota que explica que revocar el consentimiento se hace en la cuenta Microsoft.
**Criterios de aceptación:**
- [ ] Lista las cuentas con su estado (activa o inactiva).
- [ ] Conectar redirige a la `authorization_url` recibida.
- [ ] `?linked=ok` y `?linked=error` muestran su mensaje en español.
- [ ] Desvincular pide confirmación y refresca la lista; muestra la nota sobre Microsoft.
**Verificación:**
- [ ] `npx vitest run src/components/AccountsPanel.test.jsx`
- [ ] `npm run lint`
**Archivos probables:** `frontend/src/components/AccountsPanel.jsx`, `frontend/src/components/AccountsPanel.test.jsx`, `frontend/src/pages/UserDashboard.jsx`

## ✔ Checkpoint fase 4: accounts
- [ ] Todos los tests y lint pasan
- [ ] Con credenciales de Azure reales en `.env` (las pone la usuaria), vincular una cuenta real, verla en la lista y desvincularla
- [ ] Revisión con la usuaria antes de seguir

---

## Fase 5 — audit-log y sync (rama `feat/fase-05-sync`)

## T17: Modelo event_logs y log_event
**Fase:** 5 · **Tamaño:** S · **Depende de:** T05 · **Spec:** §3.9, §4
**Descripción:** Modelo `EventLog` (`event_type`, `status`, `detail` JSONB), migración y función `log_event`.
**Criterios de aceptación:**
- [ ] Un evento `sync` ok y uno de error quedan registrados con su `detail` (SPEC §3.9).
- [ ] Un evento `chatbot` se registra con `query`, `intent` y `total_results`.
- [ ] `log_event` rechaza claves `subject` y `body` en `detail`.
- [ ] La migración sube y baja sin errores.
**Verificación:**
- [ ] `pytest tests/test_event_log.py`
- [ ] `ruff check .`
**Archivos probables:** `backend/app/models/event_log.py`, `backend/app/services/audit_log.py`, `backend/alembic/versions/<rev>_event_logs.py`, `backend/tests/test_event_log.py`

## T18: MicrosoftGraphService.get_account_messages
**Fase:** 5 · **Tamaño:** S · **Depende de:** T14 · **Spec:** §3.4
**Descripción:** `get_account_messages` con `$filter` por `receivedDateTime`, `$select=id,subject,from,receivedDateTime,hasAttachments,body,bodyPreview`, `$top=50`, seguimiento de `@odata.nextLink` y cabecera `Prefer: outlook.body-content-type="text"`. Solo lectura.
**Criterios de aceptación:**
- [ ] Sigue 3 páginas simuladas con `MockTransport` y devuelve todos los mensajes.
- [ ] La petición lleva `$filter`, `$select`, `$top=50` y la cabecera `Prefer` indicados.
- [ ] Un error de Graph lanza la excepción propia del servicio.
- [ ] Solo se usan peticiones GET (no escribe en el buzón).
**Verificación:**
- [ ] `pytest tests/test_graph_messages.py`
- [ ] `ruff check .`
**Archivos probables:** `backend/app/services/microsoft_graph.py`, `backend/tests/test_graph_messages.py`

## T19: POST /emails/sync/{account_id}
**Fase:** 5 · **Tamaño:** M · **Depende de:** T12, T15, T17, T18 · **Spec:** §3.4
**Descripción:** Sincronización con validación de cuenta, rango ≤ 31 días, dedupe por `(linked_account_id, graph_message_id)`, clasificación solo de los nuevos y eventos ok/error. Responde `SyncResult`; 502 si falla Graph. Tests con fake de `MicrosoftGraphService`.
**Criterios de aceptación:**
- [ ] 120 mensajes simulados en 3 páginas guardan 120; repetir devuelve `synced = 0` y `skipped_duplicates = 120` (SPEC §3.4).
- [ ] Los correos traen `predicted_category`, `confidence`, `original_category = predicted_category` y `was_corrected = false`.
- [ ] Cuenta ajena o inactiva devuelve 404; `date_to < date_from` o rango > 31 días devuelve 422.
- [ ] Fallo de Graph devuelve 502 y deja un evento `sync` con estado `error`; el éxito deja uno `ok` con `account_id` y `synced`.
**Verificación:**
- [ ] `pytest tests/test_sync.py`
- [ ] `ruff check .`
**Archivos probables:** `backend/app/services/email_service.py`, `backend/app/routers/emails.py`, `backend/app/schemas/email.py`, `backend/tests/test_sync.py`, `backend/tests/fakes.py`

## T20: Frontend sincronización
**Fase:** 5 · **Tamaño:** S · **Depende de:** T19, T16 · **Spec:** §6, §3.4
**Descripción:** En el panel de cuentas, selector de fecha o rango y botón de sincronizar; muestra `{synced, skipped_duplicates}` o el mensaje de error.
**Criterios de aceptación:**
- [ ] Con solo `date_from` envía un día; con rango envía ambas fechas.
- [ ] Muestra "N nuevos, M ya existentes" tras una respuesta correcta.
- [ ] Muestra el `detail` en español ante 422 o 502.
- [ ] El botón se deshabilita mientras sincroniza.
**Verificación:**
- [ ] `npx vitest run src/components/SyncForm.test.jsx`
- [ ] `npm run lint`
**Archivos probables:** `frontend/src/components/SyncForm.jsx`, `frontend/src/components/SyncForm.test.jsx`, `frontend/src/components/AccountsPanel.jsx`

## T21: Prueba de rendimiento de sincronización
**Fase:** 5 · **Tamaño:** S · **Depende de:** T19 · **Spec:** §7
**Descripción:** Prueba con Graph simulado que sincroniza y clasifica 100 correos nuevos y mide el tiempo.
**Criterios de aceptación:**
- [ ] 100 correos nuevos se sincronizan y clasifican en ≤ 60 s (SPEC §7).
- [ ] La prueba mide con cronómetro y falla si se supera el límite.
- [ ] El tiempo medido queda anotado en `docs/PROGRESO.md`.
**Verificación:**
- [ ] `pytest tests/test_sync_perf.py`
- [ ] `ruff check .`
**Archivos probables:** `backend/tests/test_sync_perf.py`

## ✔ Checkpoint fase 5: audit-log y sync
- [ ] Todos los tests y lint pasan
- [ ] Sincronizar un rango real y ver el conteo; repetir no duplica
- [ ] Revisión con la usuaria antes de seguir

---

## Fase 6 — emails (rama `feat/fase-06-emails`)

## T22: GET /emails y GET /emails/{id}
**Fase:** 6 · **Tamaño:** M · **Depende de:** T12 · **Spec:** §3.5, §5
**Descripción:** Listado con filtros `category`, `account_id`, `sender`, `date_from`, `date_to`, `has_attachments`, `q`, paginación (`page_size` 20 por defecto, máx. 100) y orden `received_at` descendente; detalle por id. Devuelve `EmailPage`. La consulta filtrada queda reutilizable para el chatbot (T27).
**Criterios de aceptación:**
- [ ] Cada filtro, solo y combinado, devuelve únicamente los correos que lo cumplen (SPEC §3.5).
- [ ] `page_size = 101` devuelve 422; el valor por defecto es 20; `total` es el total filtrado.
- [ ] Un usuario no puede leer el correo de otro (404).
- [ ] El orden es `received_at` descendente.
**Verificación:**
- [ ] `pytest tests/test_emails_list.py`
- [ ] `ruff check .`
**Archivos probables:** `backend/app/services/email_service.py`, `backend/app/routers/emails.py`, `backend/app/schemas/email.py`, `backend/tests/test_emails_list.py`

## T23: GET /emails/folders y PUT /emails/{id}/category
**Fase:** 6 · **Tamaño:** S · **Depende de:** T22 · **Spec:** §3.5
**Descripción:** Conteo por categoría (carpetas virtuales) y corrección manual: si la categoría cambia, `predicted_category = nueva` y `was_corrected = true` conservando `original_category`.
**Criterios de aceptación:**
- [ ] `folders` devuelve las 6 categorías, con 0 cuando no hay correos (SPEC §3.5).
- [ ] Corregir `urgente` → `trabajo` deja `predicted_category = trabajo`, `original_category = urgente`, `was_corrected = true`.
- [ ] Corregir a la misma categoría no modifica el registro; a una inexistente devuelve 422.
- [ ] Corregir el correo de otro usuario devuelve 404.
**Verificación:**
- [ ] `pytest tests/test_emails_folders.py tests/test_emails_category.py`
- [ ] `ruff check .`
**Archivos probables:** `backend/app/services/email_service.py`, `backend/app/routers/emails.py`, `backend/tests/test_emails_folders.py`, `backend/tests/test_emails_category.py`

## T24: Frontend carpetas, tabla, filtros y paginación
**Fase:** 6 · **Tamaño:** M · **Depende de:** T22, T23, T08 · **Spec:** §6
**Descripción:** Carpetas virtuales con conteo, tabla de correos con filtros (categoría, cuenta, remitente, fechas, adjuntos, texto) y paginación.
**Criterios de aceptación:**
- [ ] Las 6 carpetas muestran su conteo y al elegir una filtran la tabla.
- [ ] Los filtros se envían como parámetros de `GET /emails`.
- [ ] La paginación cambia de página y muestra el total.
- [ ] Con 0 resultados muestra un mensaje en español.
**Verificación:**
- [ ] `npx vitest run src/components/EmailList.test.jsx`
- [ ] `npm run lint`
**Archivos probables:** `frontend/src/components/Folders.jsx`, `frontend/src/components/EmailList.jsx`, `frontend/src/components/EmailList.test.jsx`, `frontend/src/pages/UserDashboard.jsx`

## T25: Frontend modal de detalle y corrección
**Fase:** 6 · **Tamaño:** S · **Depende de:** T24, T23 · **Spec:** §6
**Descripción:** Modal con el detalle del correo y selector para corregir la categoría.
**Criterios de aceptación:**
- [ ] Al abrir una fila muestra asunto, remitente, cuerpo, categoría y confianza.
- [ ] Cambiar la categoría llama a `PUT /emails/{id}/category` y actualiza la fila y los conteos.
- [ ] Muestra que el correo fue corregido (`was_corrected`).
- [ ] El modal se cierra con Escape y con el botón.
**Verificación:**
- [ ] `npx vitest run src/components/EmailModal.test.jsx`
- [ ] `npm run lint`
**Archivos probables:** `frontend/src/components/EmailModal.jsx`, `frontend/src/components/EmailModal.test.jsx`, `frontend/src/components/EmailList.jsx`

## ✔ Checkpoint fase 6: emails
- [ ] Todos los tests y lint pasan
- [ ] Flujo completo de usuario: vincular → sincronizar → carpetas → filtrar → detalle → corregir
- [ ] Revisión con la usuaria antes de seguir

---

## Fase 7 — chatbot (rama `feat/fase-07-chatbot`)

## T26: Parser puro del chatbot
**Fase:** 7 · **Tamaño:** M · **Depende de:** T09 (constante de categorías) · **Spec:** §3.6
**Descripción:** Función pura `parse_query(query, today)`: normaliza (minúsculas, sin tildes), detecta intención (`count`, `help`, `search`) y filtros (categoría con prioridad sobre remitente, remitente, fechas relativas y absolutas, adjuntos, texto libre). Recibe "hoy" por parámetro.
**Criterios de aceptación:**
- [ ] Las 5 filas de la tabla de ejemplos de SPEC §3.6 producen el `intent` y los filtros indicados (hoy = 2026-12-02).
- [ ] La consulta con o sin tildes y en cualquier capitalización da el mismo resultado.
- [ ] "correos de salud" se toma como categoría, no como remitente.
- [ ] Soporta `dd/mm/aaaa` y "entre dd/mm/aaaa y dd/mm/aaaa".
**Verificación:**
- [ ] `pytest tests/test_chatbot_parser.py`
- [ ] `ruff check .`
**Archivos probables:** `backend/app/services/chatbot_parser.py`, `backend/tests/test_chatbot_parser.py`

## T27: POST /chatbot/query
**Fase:** 7 · **Tamaño:** S · **Depende de:** T22, T26, T17 · **Spec:** §3.6, §5
**Descripción:** Endpoint que usa el parser, reutiliza la consulta filtrada de T22 sobre los correos del usuario, devuelve máximo 20 correos, el total real, el resumen y registra un evento `chatbot`.
**Criterios de aceptación:**
- [ ] `count` devuelve `total_results` real aunque `emails` traiga como máximo 20 (SPEC §3.6).
- [ ] `help` devuelve `summary` con ejemplos y `emails` vacío.
- [ ] Sin coincidencias, `summary` es "No encontré correos que coincidan con tu consulta." y `total_results = 0`.
- [ ] Solo busca los correos del usuario autenticado y cada consulta crea un evento `chatbot` con `query`, `intent` y `total_results`.
**Verificación:**
- [ ] `pytest tests/test_chatbot_endpoint.py`
- [ ] `ruff check .`
**Archivos probables:** `backend/app/routers/chatbot.py`, `backend/app/services/email_service.py`, `backend/app/schemas/chatbot.py`, `backend/tests/test_chatbot_endpoint.py`

## T28: Frontend panel de chatbot
**Fase:** 7 · **Tamaño:** S · **Depende de:** T27, T08 · **Spec:** §6
**Descripción:** Panel con caja de texto, historial de la sesión, resumen y lista de correos devueltos.
**Criterios de aceptación:**
- [ ] Envía la consulta y muestra `summary` y los correos devueltos.
- [ ] Muestra el mensaje fijo cuando no hay resultados.
- [ ] No envía consultas vacías.
- [ ] Muestra un error en español si la API falla.
**Verificación:**
- [ ] `npx vitest run src/components/ChatbotPanel.test.jsx`
- [ ] `npm run lint`
**Archivos probables:** `frontend/src/components/ChatbotPanel.jsx`, `frontend/src/components/ChatbotPanel.test.jsx`, `frontend/src/pages/UserDashboard.jsx`

## ✔ Checkpoint fase 7: chatbot
- [ ] Todos los tests y lint pasan
- [ ] Los 5 ejemplos de SPEC §3.6 responden bien desde la UI
- [ ] Revisión con la usuaria antes de seguir

---

## Fase 8 — training (rama `feat/fase-08-training`)

## T29: ModelTrainingService
**Fase:** 8 · **Tamaño:** M · **Depende de:** T11, T12 · **Spec:** §3.7
**Descripción:** `load_csv_dataset`, `load_db_dataset` (solo `was_corrected = true`, sin demo ni vacíos), validación de mínimo 10 por categoría (422 con conteo), split 80/20 estratificado con `random_state = 42`, TF-IDF + `LogisticRegression(max_iter=1000)`, métricas completas, guardado de artefactos y recarga en memoria.
**Criterios de aceptación:**
- [ ] Los correos demo y los vacíos no entran al dataset (SPEC §3.7).
- [ ] Con una categoría bajo el mínimo falla con el conteo por categoría y no toca los artefactos.
- [ ] Con datos suficientes devuelve accuracy, precision/recall/F1 macro y por categoría, y matriz de 6×6; con la misma entrada las métricas son reproducibles.
- [ ] Tras reentrenar, `metrics.json` y `model_version` cambian y `classify_email` usa el modelo nuevo sin reiniciar.
**Verificación:**
- [ ] `pytest tests/test_training_service.py`
- [ ] `ruff check .`
**Archivos probables:** `backend/app/services/model_training_service.py`, `backend/app/ml/classifier.py`, `backend/app/schemas/training.py`, `backend/tests/test_training_service.py`

## T30: POST /admin/retrain-model
**Fase:** 8 · **Tamaño:** S · **Depende de:** T29, T07 · **Spec:** §3.7, §5
**Descripción:** Endpoint solo admin que llama al servicio y devuelve `RetrainResult`.
**Criterios de aceptación:**
- [ ] Un `usuario` o `secretaria` recibe 403 (SPEC §3.7).
- [ ] Con datos insuficientes responde 422 con el conteo por categoría.
- [ ] Con datos suficientes responde 200 con `RetrainResult` (incluye `model_version` y `samples`).
- [ ] Sin token responde 401.
**Verificación:**
- [ ] `pytest tests/test_retrain_endpoint.py`
- [ ] `ruff check .`
**Archivos probables:** `backend/app/routers/admin.py`, `backend/app/main.py`, `backend/tests/test_retrain_endpoint.py`

## ✔ Checkpoint fase 8: training
- [ ] Todos los tests y lint pasan
- [ ] El admin reentrena por API y `model_version` cambia
- [ ] Revisión con la usuaria antes de seguir

---

## Fase 9 — analytics y paneles (rama `feat/fase-09-analytics`)

## T31: GET /admin/stats
**Fase:** 9 · **Tamaño:** M · **Depende de:** T12, T11, T07 · **Spec:** §3.8, §5
**Descripción:** `StatsOut` con total y distribución por categoría, correos por cuenta y por usuario (solo conteos), confianza promedio, baja confianza (< 0.30), correcciones (número y %), matriz de confusión del último entrenamiento (de `metrics.json`) y matriz de correcciones. Roles secretaria y admin.
**Criterios de aceptación:**
- [ ] Los conteos coinciden con un conjunto de correos de prueba conocido (SPEC §3.8).
- [ ] La respuesta no contiene `subject`, `body` ni `sender` de ningún correo.
- [ ] Con 0 correos no hay división por cero (porcentajes en 0).
- [ ] Un `usuario` recibe 403; sin `metrics.json`, la matriz de entrenamiento viene `null` y no falla.
**Verificación:**
- [ ] `pytest tests/test_admin_stats.py`
- [ ] `ruff check .`
**Archivos probables:** `backend/app/services/stats_service.py`, `backend/app/routers/admin.py`, `backend/app/schemas/stats.py`, `backend/tests/test_admin_stats.py`

## T32: GET /admin/system-status y GET /admin/logs
**Fase:** 9 · **Tamaño:** S · **Depende de:** T17, T11, T07 · **Spec:** §3.8, §3.9
**Descripción:** Estado de BD, modelo cargado, `model_version` y fecha del último entrenamiento (secretaria y admin); logs paginados por `page` y `page_size` (solo admin).
**Criterios de aceptación:**
- [ ] `system-status` informa BD y modelo cargado (SPEC §3.8).
- [ ] Un `usuario` recibe 403 en ambos endpoints; una secretaria recibe 403 en `/admin/logs`.
- [ ] `/admin/logs` pagina por `page` y `page_size` (SPEC §3.9).
- [ ] Ningún `detail` devuelto contiene asunto ni cuerpo de correos.
**Verificación:**
- [ ] `pytest tests/test_admin_status_logs.py`
- [ ] `ruff check .`
**Archivos probables:** `backend/app/routers/admin.py`, `backend/app/services/stats_service.py`, `backend/app/schemas/admin.py`, `backend/tests/test_admin_status_logs.py`

## T33: Frontend dashboard de secretaria
**Fase:** 9 · **Tamaño:** M · **Depende de:** T31, T32, T08 · **Spec:** §6, §8, §18 punto 9
**Descripción:** Dashboard con `recharts` (dependencia aprobada en SPEC §18): distribución por categoría, por cuenta, por usuario, matrices (entrenamiento y correcciones), correcciones y estado del sistema. No muestra contenido de correos.
**Criterios de aceptación:**
- [ ] Muestra distribución, por cuenta, por usuario y correcciones con los datos de `/admin/stats`.
- [ ] Muestra ambas matrices y maneja `training_confusion_matrix = null`.
- [ ] Muestra el estado del sistema (BD, modelo, `model_version`).
- [ ] Sin botón de reentrenar ni vista de contenido de correos.
**Verificación:**
- [ ] `npx vitest run src/pages/SecretariaDashboard.test.jsx`
- [ ] `npm run lint`
**Archivos probables:** `frontend/src/pages/SecretariaDashboard.jsx`, `frontend/src/components/StatsCharts.jsx`, `frontend/src/components/ConfusionMatrix.jsx`, `frontend/src/pages/SecretariaDashboard.test.jsx`, `frontend/package.json`

## T34: Frontend dashboard de admin
**Fase:** 9 · **Tamaño:** M · **Depende de:** T33, T30, T32 · **Spec:** §6
**Descripción:** Lo de secretaria más botón de reentrenar con su resultado (métricas y `model_version`) y tabla de logs paginada.
**Criterios de aceptación:**
- [ ] Incluye todo lo del dashboard de secretaria.
- [ ] El botón de reentrenar muestra las métricas y el nuevo `model_version`, o el 422 con el conteo por categoría.
- [ ] Muestra los logs con paginación.
- [ ] El botón de reentrenar no aparece para la secretaria.
**Verificación:**
- [ ] `npx vitest run src/pages/AdminDashboard.test.jsx`
- [ ] `npm run lint`
**Archivos probables:** `frontend/src/pages/AdminDashboard.jsx`, `frontend/src/components/RetrainPanel.jsx`, `frontend/src/components/LogsTable.jsx`, `frontend/src/pages/AdminDashboard.test.jsx`

## ✔ Checkpoint fase 9: analytics y paneles
- [ ] Todos los tests y lint pasan
- [ ] La secretaria ve métricas; el admin reentrena y ve el nuevo `model_version`
- [ ] Revisión con la usuaria antes de seguir

---

## Fase 10 — cierre (rama `feat/fase-10-cierre`)

## T35: Rendimiento de listado y cobertura
**Fase:** 10 · **Tamaño:** M · **Depende de:** T22, T19 · **Spec:** §7
**Descripción:** Prueba de carga con 10 000 correos generados y subida de la cobertura del backend a ≥ 80 % escribiendo tests donde falte.
**Criterios de aceptación:**
- [ ] `GET /emails` paginado responde en ≤ 1 s con 10 000 correos (SPEC §7).
- [ ] `pytest --cov=app` reporta ≥ 80 %.
- [ ] Los tests nuevos prueban comportamiento, sin asserts vacíos.
- [ ] Los tiempos y la cobertura quedan anotados en `docs/PROGRESO.md`.
**Verificación:**
- [ ] `pytest tests/test_emails_perf.py`
- [ ] `pytest --cov=app --cov-fail-under=80`
- [ ] `ruff check .`
**Archivos probables:** `backend/tests/test_emails_perf.py`, más los tests que falten según el informe de cobertura

## T36: Responsive, accesibilidad, guion de demo y CLAUDE.md §7
**Fase:** 10 · **Tamaño:** M · **Depende de:** T25, T28, T34 · **Spec:** §6, §7, §15
**Descripción:** Revisión responsive a 360 px en Chrome y Edge y accesibilidad básica (etiquetas, foco, contraste), guion de demo de punta a punta de SPEC §15 y actualización de los comandos reales en CLAUDE.md §7.
**Criterios de aceptación:**
- [ ] Sin scroll horizontal a 360 px en Login, dashboard de usuario, secretaria y admin.
- [ ] Formularios con etiquetas, foco visible y navegación por teclado.
- [ ] Guion de demo en `docs/` que recorre registro → vincular → sincronizar → carpetas → corregir → chatbot → métricas → reentrenar.
- [ ] CLAUDE.md §7 refleja los comandos que realmente funcionan.
**Verificación:**
- [ ] `npm run lint` y `npm run test`
- [ ] Comprobación manual a 360 px en Chrome y Edge.
- [ ] Comprobación manual: ejecutar el guion completo.
**Archivos probables:** `frontend/src/index.css`, `docs/DEMO.md`, `CLAUDE.md`

## T37: CI con GitHub Actions y SonarCloud
**Fase:** 10 · **Tamaño:** M · **Depende de:** T35, T36 · **Spec:** §14, §15, §7
**Descripción:** PEDIR PERMISO A LA USUARIA ANTES de tocar nada (SPEC §14: tocar CI = preguntar primero). Workflow de GitHub Actions con pytest, ruff, vitest y ESLint, y análisis con SonarCloud. Los secretos del CI los configura la usuaria.
**Criterios de aceptación:**
- [ ] Hay permiso explícito de la usuaria registrado antes de empezar.
- [ ] El workflow corre pytest, ruff, vitest y ESLint y falla si alguno falla.
- [ ] SonarCloud analiza el repo y el Quality Gate aprueba (SPEC §15).
- [ ] No hay secretos en el repo.
**Verificación:**
- [ ] Ejecución del workflow en verde en la rama.
- [ ] Informe de SonarCloud con Quality Gate aprobado.
**Archivos probables:** `.github/workflows/ci.yml`, `sonar-project.properties`

## ✔ Checkpoint final: V1
- [ ] Todos los tests y lint pasan
- [ ] Se cumplen los criterios de éxito V1 de SPEC §15 (criterios de §3 como tests, demo de punta a punta, RNF de §7 medidos, Quality Gate, sin secretos ni datasets reales, `docs/PROGRESO.md` completo)
- [ ] Revisión con la usuaria antes de dar V1 por cerrada

---

## Definición de terminado (toda tarea)
- [ ] Tests y lint en verde (`pytest`, `ruff check .`, `npx vitest run`, `npm run lint` según corresponda).
- [ ] Criterios de aceptación cumplidos.
- [ ] Revisión de un agente Opus con contexto nuevo: **APROBADA** antes del commit (CLAUDE.md §1.6).
- [ ] Commit en la rama de la fase, con mensaje en español que diga qué se terminó.
- [ ] Línea en `docs/PROGRESO.md` dentro del mismo commit.
- [ ] Skill `ponytail` aplicada: el cambio más pequeño que resuelve la tarea.
- [ ] Sin secretos, `.env`, modelos `.joblib` ni datasets con correos reales.
