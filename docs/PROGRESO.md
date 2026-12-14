# Progreso — ClasiMail

## Hecho
- **2026-12-02 · Fase 0 — Especificación.** `docs/SPEC.md` aprobada: 9 módulos, endpoints, modelo de datos, criterios de aceptación, estrategia de pruebas y decisiones sobre las contradicciones de los documentos. `CLAUDE.md` apunta a ella como fuente de verdad.

- **2026-12-02 · Fase 0 — Plan.** `tasks/plan.md` (10 fases, ramas, riesgos) y `tasks/todo.md` (37 tareas T01–T37 con criterios, verificación y checkpoints).

- **2026-12-02 · Fase 1 — T01 Spike de dependencias.** `backend/requirements.txt` con versiones fijadas de SPEC §8 y `backend/tests/test_imports.py`. Python 3.12.10 en venv: todo instala e importa sin bloqueos del Control de aplicaciones de Windows; TF-IDF + LogisticRegression entrena y predice. El backend sigue en local (no hace falta Docker para la API). Se añade `uvicorn[standard]` (servidor que usan los comandos de SPEC §11). Aprobada por la revisión Opus.

- **2026-12-02 · Fase 1 — T02 Esqueleto backend.** App FastAPI con CORS restringido a `FRONTEND_URL` y `GET /api/v1/health`; `app/config.py` lee la configuración de variables de entorno (`.env` único en la raíz); config de ruff y pytest y `.gitignore`. Tests de health y CORS. Aprobada por la revisión Opus. `.env.example` lo añadió la usuaria a mano el 2026-12-10 (la regla de permisos `Edit(**/.env.*)` impide que Claude lo escriba).

- **2026-12-02 · Fase 1 — T04 Esqueleto frontend.** Vite + React 19 + React Router en `frontend/`; `src/api/client.js` (URL de `VITE_API_URL`, token de `sessionStorage`); página `Health` que muestra el estado de `/health` o un error en español; ESLint (la plantilla de Vite traía oxlint y se cambió por ESLint, que es lo aprobado) y Vitest + Testing Library + jsdom. Vite lee el `.env` de la raíz (`envDir`). Aprobada por la revisión Opus (tras un rechazo por el `envDir`).

- **2026-12-10 · Fase 1 — T03 Base de datos.** `docker-compose.yml` con PostgreSQL 16 (servicio `db`, credenciales `POSTGRES_*` del `.env` raíz); `app/db.py` (engine, `SessionLocal`, `get_db`, `Base`); Alembic inicializado con la URL de `config.py`; fixtures `db_engine` (crea `clasimail_test` si no existe) y `db` (transacción con rollback por test). Los tests de BD se saltan con aviso si no hay `DATABASE_URL`. Windows bloquea los `.exe` de `venv\Scripts` (uvicorn, pytest, alembic): se usa `python -m` y queda anotado en `CLAUDE.md` §7. Aprobada por la revisión Opus.

- **2026-12-10 · Fase 1 — Checkpoint en verde.** Backend: 21 tests y ruff; frontend: 5 tests, ESLint y build. Con PostgreSQL en Docker, backend en :8000 y frontend en :5173, la página muestra "Estado de la API: ok".

- **2026-12-10 · Fase 2 — T05 Modelos, migración y seed.** Modelos `Role` y `User` (email único y en minúsculas, con check en BD); migración `0001` que crea `roles` y `users` e inserta los 3 roles (son datos fijos, así el registro no depende del seed); `app/security.py` con bcrypt directo; `python -m app.seed` idempotente que crea admin y secretaria desde `SEED_*` sin imprimir contraseñas. Los tests ya crean el esquema con Alembic (no con `create_all`) y un test con `compare_metadata` vigila que modelos y migraciones no se desvíen. Aprobada por la revisión Opus.

- **2026-12-10 · Fase 2 — T06 POST /auth/register.** Router `auth` delgado, `AuthService.register` (rol `usuario`, hash bcrypt, 409 si el correo existe en cualquier capitalización, también ante una carrera por el UNIQUE) y schemas `RegisterIn`/`UserOut`. El correo se valida con un tipo `Email` propio en vez de `EmailStr` (exigiría `email-validator`, no aprobada) y la contraseña admite de 8 a 72 bytes (límite de bcrypt): delta spec `docs/SPEC-email-sin-emailstr.md`. Fixture `api_client` que usa la sesión de test. Aprobada por la revisión Opus.

- **2026-12-10 · Fase 2 — T07 Login, /auth/me y roles.** `POST /auth/login` con JWT HS256 (`sub` = id como texto, `role`, `exp` según `JWT_EXPIRE_MINUTES`); mismo 401 para correo inexistente y contraseña errónea, con verificación contra un hash ficticio para no delatar correos por tiempo. `GET /auth/me`. `app/deps.py` con `get_current_user` (401 si falta, caduca o se manipula el token; el rol sale de la BD, no del token) y `require_role` (403). Sin `JWT_SECRET` el backend no firma tokens (error explícito). Aprobada por la revisión Opus.

- **2026-12-10 · Fase 2 — T08 Frontend registro, login y rutas por rol.** Páginas `Login` y `Register` (errores 401/409/422 en español), sesión (`token` y `role`) en `sessionStorage` (`src/auth.js`), `ProtectedRoute` que manda sin sesión a `/login` y con otro rol al panel propio, paneles vacíos de usuario, secretaria y admin con "Cerrar sesión". `client.js` ahora devuelve `status` y `detail` en los errores, acepta respuestas 204 y solo pone `Content-Type` JSON si el cuerpo es texto. La página de estado pasa a `/estado`. Aprobada por la revisión Opus (re-revisada tras añadir `autoComplete` y tratar el 422 del login como credenciales incorrectas).

- **2026-12-10 · Fase 2 — Checkpoint en verde.** Backend: 52 tests (ninguno saltado) y ruff; frontend: 22 tests, ESLint y build. Prueba en el navegador con PostgreSQL, backend en :8000 (con un `JWT_SECRET` temporal en el proceso) y frontend en :5173: registro, error de credenciales, login y cierre de sesión; admin y secretaria creados con `seed_users` entran a sus paneles; un rol ajeno vuelve a su panel. Las cuentas de prueba se borraron. Bitácora en `docs/bitacora/fase-02-auth.md`.

- **2026-12-13 · Fase 3 — T10 preprocess_text.** `app/ml/preprocess.py` (minúsculas, sin HTML ni entidades, URLs, correos, tildes, números ni signos; idempotente) y `app/ml/stopwords_es.py` con 226 stopwords propias sin tildes y sin NLTK. Se dejaron fuera de la lista `ahora`, `ya`, `antes` y `dia` porque señalan urgencia o spam. 18 tests. Aprobada por la revisión Opus (re-revisada tras quitar esas palabras de la lista).

- **2026-12-13 · Fase 3 — T09 Dataset y categorías.** `backend/data/base_dataset.csv` sintético en español escrito para el proyecto (248 filas: trabajo 43 y 41 por cada una de las demás; sin correos, URLs, nombres ni datos reales), constante única `CATEGORIES` en `app/ml/categories.py` y `GET /api/v1/categories` autenticado (401 sin token). Tests del dataset (cabecera, mínimo por categoría, sin vacíos, duplicados ni correos/URLs) y del endpoint. Accuracy orientativa medida por la revisión: 0.88 en validación cruzada de 5 particiones. Aprobada por la revisión Opus.

- **2026-12-13 · Fase 3 — T11 Classifier.** `app/ml/classifier.py`: clase `Classifier` (directorio de artefactos y CSV por parámetro) que entrena TF-IDF (1-2 gramas) + `LogisticRegression` con split 80/20 estratificado, guarda `model.joblib`, `vectorizer.joblib` y `metrics.json` (versión `YYYYMMDDTHHMMSS` en UTC, muestras, accuracy, precision/recall/f1 macro, por categoría y matriz de confusión), `load_model_and_vectorizer`, `ensure_model_artifacts` (no reentrena si existen) y `classify_email` con umbral `apply_threshold` (< 0.30 ⇒ `otros`). Se carga al arrancar en el `lifespan` de `main.py` y se inyecta con `get_classifier` (`deps.py`). Tests con un CSV mínimo de fixture y `tmp_path`. **Accuracy de test con el CSV base: 0.82 (f1 macro 0.813)**, por encima del umbral orientativo de 0.70. Los artefactos quedan fuera de git. Aprobada por la revisión Opus.

- **2026-12-13 · Fase 3 — T12 Modelo emails y POST /emails/classify.** Modelo `Email` con las 17 columnas de SPEC §4, único `uq_emails_account_message` e índices `ix_emails_owner_category` e `ix_emails_owner_received`; `linked_account_id` queda entero nulo sin FK hasta T13. Migración `0002`. Schemas `EmailClassifyIn` (asunto y cuerpo no vacíos), `EmailOut` y `EmailClassifyResponse`; `EmailService.create_classified_email` guarda el correo demo (`linked_account_id = null`, `is_synced_from_microsoft = false`, `original_category = predicted_category`, `was_corrected = false`). `POST /api/v1/emails/classify` responde 201 con el correo y `model_version`. Tests con el clasificador del fixture inyectado por `dependency_overrides`. Aprobada por la revisión Opus.

- **2026-12-13 · Fase 3 — Checkpoint en verde.** Backend: 86 tests (ninguno saltado) y ruff. Con PostgreSQL, la migración `0002` aplicada y el backend arrancado (con un `JWT_SECRET` temporal en el proceso), el primer arranque crea `app/ml/artifacts/` (fuera de git) y `POST /api/v1/emails/classify` devuelve categoría, confianza y `model_version`: 5 textos de prueba (educación, spam, salud, urgente, trabajo) quedan bien clasificados, con confianzas de 0.31 a 0.69. Sin token, 401. La cuenta y los correos de prueba se borraron.

## En curso
- Revisión de la fase 3 con la usuaria (probar `POST /emails/classify`).
- Revisión de la fase 2 con la usuaria: añadir `JWT_SECRET` y `SEED_*` al `.env`, ejecutar el seed y repetir el checkpoint a mano.

## Pendiente
- Implementar los módulos en el orden de `docs/SPEC.md` §2: `auth` → `classifier` → `accounts` → `audit-log` → `sync` → `emails` → `chatbot` → `training` → `analytics`.

## Decisiones
- Ver `CLAUDE.md` §3 y `docs/SPEC.md` §17–§18.
- Delta specs: `docs/SPEC-email-sin-emailstr.md` (validación de correo sin `EmailStr`, contraseña ≤ 72 bytes).
