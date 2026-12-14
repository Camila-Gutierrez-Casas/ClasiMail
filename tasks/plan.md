# Plan de implementación: ClasiMail V1

Spec de origen: docs/SPEC.md (aprobada el 2026-12-02). Normas de proceso: CLAUDE.md §1. El detalle de cada tarea (criterios, verificación, archivos) vive en `tasks/todo.md`.

## Resumen

ClasiMail clasifica en 6 categorías los correos de hasta 3 cuentas Microsoft por usuario (TF-IDF + regresión logística), con chatbot por reglas, métricas para secretaria/admin y reentrenamiento manual del admin (SPEC §1). Se construye en 10 fases, una por módulo o grupo de módulos, siguiendo el orden de SPEC §2: `auth` → `classifier` → `accounts` → `audit-log` → `sync` → `emails` → `chatbot` → `training` → `analytics`. Son 37 tareas pequeñas (S/M); cada una deja algo funcionando y probado, con su frontend, y cierra con un commit propio. La Fase 0 (especificación) ya está hecha.

## Decisiones de arquitectura

1. **Corte vertical (SPEC §2).** Cada tarea deja algo funcionando y probado. El frontend avanza junto al módulo del backend; no se hace "todo el backend y luego todo el frontend".
2. **Una rama por fase (CLAUDE.md §1.5).** `feat/fase-NN-<nombre>`, creada desde `main` tras fusionar la fase anterior; si aún no se fusionó, se encadena desde la rama anterior. Nunca se commitea en `main`. No hay `push` sin que la usuaria lo pida.
3. **"Sección" = una tarea.** Cada tarea termina en un commit propio, con tests y lint en verde y su línea en `docs/PROGRESO.md` dentro del mismo commit (CLAUDE.md §1.5, SPEC §14).
4. **Graph y OAuth con `httpx`, sin MSAL (SPEC §8).** Los tests de `MicrosoftGraphService` usan `httpx.MockTransport`; los tests de endpoints usan un fake de `MicrosoftGraphService` inyectado con `app.dependency_overrides` (SPEC §13). Sin dependencias extra y sin llamadas reales a Microsoft.
5. **Categorías en una constante única** (`app/ml/categories.py`), expuesta por `GET /categories` y usada para validar (SPEC §7 Modularidad, §12).
6. **Modelo cargado una vez al arrancar** (evento `lifespan` de FastAPI) y recargado en memoria tras reentrenar, sin reiniciar (SPEC §3.7).
7. **Configuración con `os.environ` y un dataclass pequeño** en `app/config.py`, con los nombres de SPEC §9, y `python-dotenv` para cargar el `.env` único de la raíz (el mismo que usa Docker Compose). Sin `pydantic-settings`. Los tests fijan sus propios valores y no dependen de un `.env` real.
8. **Capas delgadas (SPEC §12).** Routers validan y delegan; la lógica vive en `services`; modelos sin lógica; schemas Pydantic v2 según SPEC §5.
9. **Pruebas contra PostgreSQL real** (`clasimail_test`, Docker) con transacción y rollback por test (SPEC §13). El clasificador se prueba con un dataset mínimo de fixture, no con el CSV base.
10. **Privacidad por diseño.** Secretaria y admin solo reciben conteos (SPEC §3.8); `event_logs` nunca guarda cuerpos de correo (SPEC §3.9); la app no escribe en el buzón (SPEC §14).
11. **`.gitignore` en la raíz desde T02** (hoy no existe): `venv/`, `node_modules/`, `.env*` salvo `.env.example`, artefactos del modelo, `__pycache__/`.

## Fases y ramas

| Fase | Módulo(s) SPEC §2 | Rama | Tareas |
|---|---|---|---|
| 0 | Especificación | (hecha: docs/SPEC.md aprobada) | — |
| 1 | Fundaciones | `feat/fase-01-fundaciones` | T01–T04 |
| 2 | `auth` | `feat/fase-02-auth` | T05–T08 |
| 3 | `classifier` (+ `POST /emails/classify`) | `feat/fase-03-classifier` | T09–T12 |
| 4 | `accounts` | `feat/fase-04-accounts` | T13–T16 |
| 5 | `audit-log` + `sync` | `feat/fase-05-sync` | T17–T21 |
| 6 | `emails` | `feat/fase-06-emails` | T22–T25 |
| 7 | `chatbot` | `feat/fase-07-chatbot` | T26–T28 |
| 8 | `training` | `feat/fase-08-training` | T29–T30 |
| 9 | `analytics` + paneles | `feat/fase-09-analytics` | T31–T34 |
| 10 | Cierre | `feat/fase-10-cierre` | T35–T37 |

## Índice de tareas por fase

### Fase 1 — Fundaciones
- [x] T01: Spike de dependencias en Windows
- [x] T02: Esqueleto backend (health, config, CORS, ruff/pytest)
- [x] T03: Base de datos (Docker, SQLAlchemy, Alembic, conftest)
- [x] T04: Esqueleto frontend (Vite, Router, cliente API, Vitest)

**Checkpoint fase 1:** backend y frontend arrancan, `/health` responde, tests en verde en ambos. **En verde (2026-12-10).**

### Fase 2 — auth
- [x] T05: Modelos roles y users, migración y seed idempotente
- [x] T06: `POST /auth/register`
- [x] T07: `POST /auth/login`, `GET /auth/me`, dependencias de rol
- [x] T08: Frontend Registro, Login, rutas por rol y logout

**Checkpoint fase 2:** registro e inicio de sesión desde la UI; admin y secretaria del seed entran a su dashboard. **En verde (2026-12-10).**

### Fase 3 — classifier
- [x] T09: Dataset sintético, constante de categorías y `GET /categories`
- [x] T10: `preprocess_text` y stopwords propias
- [x] T11: `Classifier` (entrenar, artefactos, umbral 0.30, lifespan)
- [x] T12: Modelo `emails`, migración y `POST /emails/classify`

**Checkpoint fase 3:** clasificar un texto por la API devuelve categoría, confianza y `model_version`. **En verde (2026-12-13).**

### Fase 4 — accounts
- [ ] T13: Modelo `linked_accounts` y cifrado Fernet
- [ ] T14: `MicrosoftGraphService` (OAuth con httpx)
- [ ] T15: Endpoints `connect`, `callback`, `GET /accounts`, `DELETE /accounts/{id}`
- [ ] T16: Frontend panel de cuentas

**Checkpoint fase 4:** con credenciales reales de Azure, vincular y desvincular una cuenta real.

### Fase 5 — audit-log y sync
- [ ] T17: Modelo `event_logs` y `log_event`
- [ ] T18: `MicrosoftGraphService.get_account_messages`
- [ ] T19: `POST /emails/sync/{account_id}`
- [ ] T20: Frontend sincronización
- [ ] T21: Prueba de rendimiento de 100 correos

**Checkpoint fase 5:** sincronizar un rango real y ver el conteo; repetir no duplica.

### Fase 6 — emails
- [ ] T22: `GET /emails` con filtros y `GET /emails/{id}`
- [ ] T23: `GET /emails/folders` y `PUT /emails/{id}/category`
- [ ] T24: Frontend carpetas, tabla, filtros y paginación
- [ ] T25: Frontend modal de detalle y corrección

**Checkpoint fase 6:** vincular → sincronizar → carpetas → filtrar → detalle → corregir.

### Fase 7 — chatbot
- [ ] T26: Parser puro del chatbot
- [ ] T27: `POST /chatbot/query`
- [ ] T28: Frontend panel de chatbot

**Checkpoint fase 7:** los 5 ejemplos de SPEC §3.6 funcionan desde la UI.

### Fase 8 — training
- [ ] T29: `ModelTrainingService`
- [ ] T30: `POST /admin/retrain-model`

**Checkpoint fase 8:** el admin reentrena por API y `model_version` cambia.

### Fase 9 — analytics y paneles
- [ ] T31: `GET /admin/stats`
- [ ] T32: `GET /admin/system-status` y `GET /admin/logs`
- [ ] T33: Frontend dashboard secretaria
- [ ] T34: Frontend dashboard admin

**Checkpoint fase 9:** secretaria ve métricas; admin reentrena y ve el nuevo `model_version`.

### Fase 10 — cierre
- [ ] T35: Rendimiento de listado y cobertura ≥ 80 %
- [ ] T36: Responsive, accesibilidad, guion de demo y CLAUDE.md §7
- [ ] T37: CI y SonarCloud (pedir permiso antes)

**Checkpoint final:** criterios de éxito V1 de SPEC §15.

## Grafo de dependencias

```
T01 → T02 → T03 → T05 → T06 → T07 → T08
        │     │                 │      └→ (T08 también necesita T04)
        │     └→ T13 (necesita T05)
        ├→ T04 → T08
        ├→ T09 (necesita T07) → T11 (T10 en paralelo) → T12 (necesita T03, T07)
        │    └→ T26
        └→ T14
T13 + T14 + T07 → T15 → T16 (necesita T08)
T05 → T17 ; T14 → T18
T12 + T15 + T17 + T18 → T19 → T20 (necesita T16) ; T19 → T21
T12 → T22 → T23 → T24 (necesita T08) → T25
T22 + T26 + T17 → T27 → T28
T11 + T12 → T29 → T30 (necesita T07)
T12 + T11 → T31 ; T17 + T11 → T32
T31 + T32 → T33 → T34 (necesita T30)
T19 + T22 → T35 ; T25 + T28 + T34 → T36 ; todo → T37
```

## Paralelización

- Tras fijar el contrato (schemas de SPEC §5) de cada fase, la tarea de frontend de esa fase puede ir en paralelo con la de backend (p. ej. T16 con T15 sobre un cliente simulado, T24 con T22/T23, T28 con T27).
- Las migraciones Alembic siempre son secuenciales, aunque las tareas que las generan sean paralelas (una sola cabeza de revisión).
- Dentro de la Fase 3, T09 y T10 son independientes; T14 (Graph OAuth) solo necesita T02 y puede adelantarse.
- Las fases 7 (chatbot) y 8 (training) son independientes entre sí después de la fase 6.
- Reparto de modelos según CLAUDE.md §1.1: Opus decide y revisa; Sonnet escribe código y tests; Haiku lee y resume. Las tareas independientes se lanzan en paralelo.

## Riesgos y mitigaciones

| Riesgo | Impacto | Mitigación |
|---|---|---|
| El Control de aplicaciones de Windows de esta máquina ya bloqueó las DLL de pandas; numpy, scipy, scikit-learn, psycopg, bcrypt o cryptography podrían bloquearse igual | ALTO: sin ML o sin BD no hay proyecto | T01 es un spike: instala las dependencias en el venv e importa cada una antes de construir nada. Alternativa si falla: ejecutar el backend dentro de Docker (servicio `api` en docker-compose) y correr los tests ahí |
| La usuaria debe registrar la app en Entra ID y poner `MS_CLIENT_ID` y `MS_CLIENT_SECRET` en `.env`; sin eso no hay prueba manual real de vinculación ni sincronización | Medio | Todo se prueba con fakes y `MockTransport`; la prueba manual real es el checkpoint de las fases 4 y 5 |
| Dataset sintético pequeño: baja confianza y muchos `otros` | Medio: mala demo y clasificación poco útil | Al menos 30 ejemplos variados por categoría; medir métricas en T11 y ampliar el dataset si la accuracy de test es < 0.70 (umbral interno orientativo, no requisito de la SPEC) |
| Base de pruebas PostgreSQL en Docker en Windows (arranque lento, puertos ocupados) | Medio: tests lentos o intermitentes | `conftest` crea `clasimail_test` y usa transacción con rollback por test; documentar el puerto en `.env.example` |
| Cuentas personales (tenant `common`) con `Mail.Read` pueden requerir consentimiento adicional | Bajo-medio | Documentar en el manual y en la nota de la UI de cuentas (T16) |
| SonarCloud y CI requieren cuenta y aprobación de la usuaria (SPEC §14: tocar CI = preguntar primero) | Medio: puede bloquear SPEC §15 | T37 queda al final y se pide permiso antes de tocar nada |
| Rendimiento de listado con 10 000 correos | Medio: incumple SPEC §7 | Índices de SPEC §4 desde T12 y prueba de carga en T35 |

## Preguntas abiertas

Ninguna bloqueante.

- Credenciales de Azure: las pone la usuaria en `.env` cuando lleguemos a la fase 4.
- Permiso para CI/SonarCloud en T37.
