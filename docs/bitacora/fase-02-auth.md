# Bitácora — Fase 2: Autenticación

Documento de portafolio. Explica qué se construyó en la segunda fase de ClasiMail, cómo se trabajó y qué problemas reales aparecieron por el camino.

## 1. Resumen

ClasiMail es una aplicación web que clasifica los correos de cuentas Microsoft (Outlook, Hotmail, Microsoft 365) en seis categorías: `trabajo`, `educacion`, `urgente`, `salud`, `spam` y `otros`. Usa Machine Learning (TF-IDF + regresión logística) y un chatbot de consulta basado en reglas, sin LLM. Es un proyecto de grado de la Universidad de Cundinamarca, extensión Facatativá.

La fase 2 entrega la primera función de negocio: quién puede entrar a la aplicación y con qué permisos.

- Modelos `roles` y `users`, con su migración y un seed para crear las cuentas administrativas.
- Registro de usuarios (`POST /auth/register`).
- Inicio de sesión con JWT (`POST /auth/login`), consulta de la sesión (`GET /auth/me`) y dependencias de rol en el backend.
- Frontend con pantallas de registro e inicio de sesión, rutas protegidas por rol y un panel vacío para usuario, secretaria y admin.

Además se atendieron las notas pendientes de la revisión de la fase 1: los tests ya no crean el esquema con `create_all`, sino con las migraciones, y el cliente HTTP del frontend maneja mejor los errores y las respuestas sin cuerpo.

## 2. Stack

| Capa | Tecnología | Uso en la fase 2 |
|---|---|---|
| API | FastAPI | `/auth/register`, `/auth/login`, `/auth/me` |
| Seguridad | bcrypt (directo, sin passlib), PyJWT (HS256) | Hash de contraseñas y tokens de sesión |
| Persistencia | SQLAlchemy 2, Alembic | Modelos `Role` y `User`, migración `0001` |
| Validación | Pydantic v2 | Schemas de registro y login, tipo `Email` propio |
| Frontend | React 19, Vite, React Router | Login, registro, `ProtectedRoute`, paneles por rol |
| Tests y lint backend | pytest, ruff | 52 tests |
| Tests y lint frontend | Vitest, Testing Library, ESLint | 22 tests |

## 3. Cómo se trabajó

Se mantuvo el flujo de la fase 1 (especificación primero, roles por modelo, revisión independiente antes de cada commit y un commit por tarea; ver [la bitácora de la fase 1](fase-01-fundaciones.md)). Esto es lo nuevo:

- **Rama nueva desde `main`.** `feat/fase-02-auth` se creó después de fusionar el pull request de la fase 1.
- **Trabajo en paralelo.** La pantalla de login (T08, frontend) se escribió al mismo tiempo que los modelos (T05), porque el contrato de login ya estaba fijado en `docs/SPEC.md` §5. Se revisó mientras se hacía T07 y se commiteó después de T07, respetando su dependencia.
- **Cuatro aprobaciones a la primera.** Las cuatro tareas fueron APROBADAS por la revisión Opus sin rechazos. T08 se volvió a revisar tras aplicar dos mejoras no bloqueantes que la propia revisión sugirió: `autoComplete` en los campos y mostrar el 422 del login como "Correo o contraseña incorrectos.".
- **La revisión pidió documentar una desviación.** En T06 se usó un tipo `Email` propio en vez de `EmailStr`, y se dejó por escrito en una delta spec (`docs/SPEC-email-sin-emailstr.md`).
- **Prueba de punta a punta del orquestador.** Con la base de datos, el backend y el frontend en marcha, se recorrió el flujo en el navegador (ver sección 6).

### Mi papel en el proyecto
La IA escribe y revisa código; las decisiones y la validación son mías.

- **Revisé y aprobé el checkpoint de la fase 1** y fusioné su pull request en GitHub antes de empezar.
- **Fijé el alcance y el orden de la fase:** T05 → T06 → T07, con T08 en paralelo cuando el contrato de login estuviera fijado. Revisión Opus obligatoria antes de cada commit y nada de push sin mi permiso.
- **Decidí cómo nacen las cuentas administrativas:** admin y secretaria salen de un seed con variables `SEED_*` que pongo yo en el `.env`, sin registro público y sin que la IA vea las credenciales.
- **Delegué las decisiones técnicas menores**, con la condición de que quedaran registradas: tipo `Email` en lugar de `EmailStr`, roles dentro de la migración y límite de 72 bytes en la contraseña.
- **Añado `JWT_SECRET` y `SEED_*` a mi `.env`, ejecuto el seed y valido el checkpoint a mano.**
- (Pendiente de mi validación del checkpoint.)

## 4. Paso a paso por tarea

### T05 — Modelos `roles` y `users`, migración y seed
- **Objetivo:** tener en la base de datos a quién autenticar y con qué rol.
- **Qué se hizo:**
  - Modelos `Role` y `User`.
  - Migración `0001` hecha a mano: crea `roles` y `users` e inserta los tres roles. Los datos de referencia fijos viven en la migración, así el registro no depende del seed.
  - Restricción en la base de datos `email = lower(email)`, además del `UNIQUE`.
  - `app/security.py` con bcrypt directo, sin passlib.
  - `python -m app.seed`, idempotente: crea admin y secretaria desde las variables `SEED_*`, nunca imprime contraseñas y, si faltan variables, sale con código 1 nombrando solo las que faltan.
  - Se atendió la nota de la revisión de la fase 1: los tests ya no usan `create_all`. El `conftest` borra el esquema de `clasimail_test` y aplica las migraciones de Alembic. Un test con `compare_metadata` comprueba que modelos y migraciones coinciden, y otro prueba `downgrade -1` seguido de `upgrade head`.
- **Verificación:** tests y ruff en verde, aprobada por la revisión Opus.
- **Commit:** `ae153da`.

### T06 — Registro de usuarios
- **Objetivo:** que una persona pueda crear su cuenta con rol `usuario`.
- **Qué se hizo:**
  - `POST /auth/register`, con un router delgado y un `AuthService`.
  - Responde 409 si el correo ya existe en cualquier capitalización. También si dos registros compiten a la vez, capturando el `IntegrityError` del `UNIQUE`.
  - Tipo `Email` propio (recorta espacios, pasa a minúsculas, valida con regex) en lugar de `EmailStr`, que exige la dependencia `email-validator`, no aprobada. Quedó documentado en `docs/SPEC-email-sin-emailstr.md`.
  - Contraseña de 8 a 72 bytes.
- **Verificación:** tests de registro, duplicados y validación; aprobada por la revisión Opus, que pidió documentar la desviación de `EmailStr`.
- **Commit:** `550966d`.

### T07 — Login, `/auth/me` y dependencias de rol
- **Objetivo:** iniciar sesión, saber quién es el usuario y proteger rutas por rol.
- **Qué se hizo:**
  - `POST /auth/login` con JWT HS256: `sub` (el id como texto), `role`, `iat` y `exp` según `JWT_EXPIRE_MINUTES` (60 por defecto).
  - Mismo 401 y mismo mensaje para correo inexistente y contraseña errónea. Con correo inexistente se verifica contra un hash ficticio, para que el tiempo de respuesta no delate qué correos existen.
  - `GET /auth/me`.
  - `app/deps.py` con `get_current_user` y `require_role`. `get_current_user` responde 401 si falta el token, está caducado, la firma está alterada o es de otra clave, el `sub` no es numérico o el usuario ya no existe. El rol se lee de la base de datos, no del token, así que un token antiguo o con un `role: admin` falsificado no da permisos. `require_role` responde 403.
  - `decode` solo acepta HS256, lo que bloquea `alg: none`.
  - Sin `JWT_SECRET`, el backend se niega a firmar (`RuntimeError`) en lugar de usar una clave vacía.
- **Verificación:** tests de token caducado, alterado, de otra clave, con rol falsificado y de acceso por rol; aprobada por la revisión Opus.
- **Commit:** `79a2c6f`.

### T08 — Registro, login y rutas por rol en el frontend
- **Objetivo:** que la persona pueda registrarse, entrar y llegar al panel de su rol.
- **Qué se hizo:**
  - Páginas de Login y Registro, con los errores 401, 409 y 422 en español.
  - Sesión (`token` y `role`) en `sessionStorage`.
  - `ProtectedRoute`: sin sesión lleva a `/login`; con otro rol, al panel propio.
  - Paneles vacíos de usuario, secretaria y admin, con "Cerrar sesión".
  - La página de estado de la API pasa a `/estado`.
  - Notas de la revisión de la fase 1 resueltas en `client.js`: los errores traen `status` y `detail`, las respuestas 204 devuelven `null` y el `Content-Type` JSON solo se pone si el cuerpo es texto, para no romper futuras subidas con `FormData`.
  - El rol guardado en `sessionStorage` solo decide la ruta que se muestra; la autorización real es del backend.
- **Verificación:** 22 tests de frontend, ESLint y build sin errores; aprobada por la revisión Opus, y re-revisada tras las dos mejoras menores.
- **Commit:** `d0b28ef`.
- **Cierre de la fase:** commit del checkpoint.

## 5. Problemas reales y cómo se resolvieron

| Problema | Causa | Solución |
|---|---|---|
| Una contraseña muy larga habría causado un error 500 | bcrypt 5 lanza error con contraseñas de más de 72 bytes | Límite de 8 a 72 bytes en el schema de registro y 401 controlado en el login. |
| `EmailStr` no se podía usar | Exige `email-validator`, una dependencia no aprobada | Tipo `Email` propio y delta spec `docs/SPEC-email-sin-emailstr.md`. |
| PyJWT habría rechazado el token | Exige que `sub` sea texto y el id es un entero | Se guarda el id como string y se convierte al leerlo. |
| ruff avisaba B008 en las dependencias de FastAPI | Prohíbe `Depends()` como valor por defecto | Se usa `Annotated[..., Depends(...)]`. |
| Los tests podían desviarse de las migraciones | Creaban las tablas con `create_all` | Esquema construido con Alembic y un test con `compare_metadata`. |
| El `.env` no tenía `JWT_SECRET` ni `SEED_*` | La IA no puede escribir archivos `.env*` (regla de seguridad) | Los añado yo a mano. La prueba de punta a punta usó un secreto temporal solo en el proceso de prueba. |

## 6. Resultado del checkpoint

| Comprobación | Resultado |
|---|---|
| Backend: pytest | 52 tests, todos contra PostgreSQL, ninguno saltado |
| Backend: ruff | Limpio |
| Frontend: Vitest | 22 tests |
| Frontend: ESLint y build | Sin errores |

Prueba de punta a punta del orquestador (2026-12-10), con PostgreSQL, el backend en el puerto 8000 y el frontend en el 5173, en el navegador:

- Registro con el correo en mayúsculas: muestra "Cuenta creada".
- Login con contraseña errónea: muestra "Correo o contraseña incorrectos.".
- Login correcto: lleva al panel de usuario.
- Un usuario que va a `/admin` vuelve a su panel.
- Cerrar sesión lleva a `/login` y borra el token.
- Admin y secretaria (cuentas de prueba temporales creadas con el seed) entran a sus paneles, y el admin que intenta ir a `/secretaria` vuelve al suyo.
- `/auth/me` responde id, nombre, correo y rol, sin el hash de la contraseña.
- La vista móvil de 375 px se ve correcta.
- Las cuentas de prueba se borraron al terminar.

## 7. Cómo ejecutarlo

Igual que en la fase 1 (Python 3.11+, Node 18+, Docker Desktop, base de datos con `docker compose up -d db`), más lo siguiente.

Añadir al `.env`:

- `JWT_SECRET`: cadena aleatoria de al menos 32 caracteres. Se puede generar con `python -c "import secrets; print(secrets.token_urlsafe(48))"`.
- `JWT_EXPIRE_MINUTES`: opcional, 60 por defecto.
- `SEED_ADMIN_EMAIL`, `SEED_ADMIN_PASSWORD`, `SEED_SECRETARIA_EMAIL`, `SEED_SECRETARIA_PASSWORD`: las contraseñas, de mínimo 8 caracteres.

Migraciones y seed, desde `backend/`:

```powershell
python -m alembic upgrade head
python -m app.seed
```

Backend y frontend:

```powershell
# Backend (desde backend/)
python -m uvicorn app.main:app --reload --port 8000

# Frontend (desde frontend/)
npm run dev
```

Páginas: `/registro`, `/login`, `/usuario`, `/secretaria`, `/admin` y `/estado`.

Tests y lint:

```powershell
# Backend (desde backend/)
python -m pytest -rs
ruff check .

# Frontend (desde frontend/)
npm run test
npm run lint
```

## 8. Siguiente fase

Fase 3: clasificador. Se trabajará en la rama `feat/fase-03-classifier`, con un dataset sintético en español, la constante de categorías y `GET /categories`, `preprocess_text`, el `Classifier` (TF-IDF + regresión logística con umbral de confianza de 0.30) y `POST /emails/classify`. Mismo flujo de tareas, revisión independiente y un commit por tarea.

Especificación completa: [`docs/SPEC.md`](../SPEC.md).
