# Bitácora — Fase 1: Fundaciones

Documento de portafolio. Explica qué se construyó en la primera fase de ClasiMail, cómo se trabajó y qué problemas reales aparecieron por el camino.

## 1. Resumen

ClasiMail es una aplicación web que clasifica los correos de cuentas Microsoft (Outlook, Hotmail, Microsoft 365) en seis categorías: `trabajo`, `educacion`, `urgente`, `salud`, `spam` y `otros`. Usa Machine Learning (TF-IDF + regresión logística) y un chatbot de consulta basado en reglas, sin LLM. Es un proyecto de grado de la Universidad de Cundinamarca, extensión Facatativá.

La fase 1 no entrega funciones de negocio. Deja listos los cimientos sobre los que se construirán las demás:

- Un backend FastAPI con configuración, CORS restringido y un endpoint de salud.
- Una base de datos PostgreSQL en Docker, con migraciones y tests aislados.
- Un frontend React que habla con el backend y maneja sus errores.
- Tests y lint en ambos lados, todo en verde.

Antes de escribir código se verificó algo poco habitual: que las dependencias de ML funcionan en la máquina de desarrollo (Windows con restricciones de seguridad).

## 2. Stack

| Capa | Tecnología | Uso en la fase 1 |
|---|---|---|
| API | FastAPI (Python 3.12 en el venv) | `/api/v1/health`, CORS |
| Persistencia | SQLAlchemy 2, Alembic, psycopg 3 | Engine, sesión, migraciones inicializadas |
| Validación | Pydantic v2 | Base para los schemas de las fases siguientes |
| ML | scikit-learn | Verificado en el spike (TF-IDF + LogisticRegression) |
| Base de datos | PostgreSQL 16 en Docker Compose | Servicio `db` con healthcheck |
| Frontend | React 19, Vite, React Router | Página de estado de la API |
| Tests y lint backend | pytest, ruff | 21 tests |
| Tests y lint frontend | Vitest, Testing Library, ESLint | 5 tests |

## 3. Cómo se trabajó

### Especificación primero
`docs/SPEC.md` es la fuente de verdad: módulos, endpoints, modelo de datos, criterios de aceptación y decisiones sobre contradicciones entre los documentos del proyecto. Sobre ella se hizo un plan por fases y tareas (`tasks/plan.md`, `tasks/todo.md`), cada tarea con criterios de aceptación y una verificación concreta.

### Desarrollo asistido por IA con roles separados

| Rol | Modelo | Qué hace |
|---|---|---|
| Orquestador | Claude Opus | Analiza, decide, parte el trabajo y acepta o rechaza resultados. |
| Escritor | Claude Sonnet | Implementa código, tests y documentación. |
| Revisor | Claude Opus, contexto nuevo | Revisa cada tarea antes de su commit. |

Reglas del flujo:

- **Revisión independiente antes de cada commit.** El revisor no ve la conversación previa. Ejecuta los tests y el lint, comprueba los criterios de aceptación uno por uno, aplica una revisión de calidad al diff y responde APROBADA o RECHAZADA con hallazgos por archivo y línea.
- **El orquestador verifica por sí mismo.** Corre los tests y lee el diff en lugar de fiarse del reporte de un agente.
- **Un commit por tarea**, con mensaje en español y registro en `docs/PROGRESO.md`.
- **Cambio mínimo.** Se resuelve la tarea completa con el menor código posible, sin sobreingeniería.
- **Rechazos reales.** La tarea T04 fue rechazada una vez (ver más abajo) y se corrigió antes de commitear.

### Mi papel en el proyecto
La IA escribe y revisa código; las decisiones y la validación son mías.

- **Definí el problema y el alcance.** ClasiMail es mi proyecto de grado: qué clasifica, para quién y con qué roles (usuario, secretaria, admin).
- **Resolví las contradicciones de la documentación.** Los documentos académicos no coincidían, y elegí: 6 categorías fijas, de 1 a 3 cuentas Microsoft por usuario, login propio con JWT (Microsoft solo para vincular correos), tokens cifrados y umbral de confianza de 0.30 (`CLAUDE.md` §3).
- **Aprobé la especificación y el plan** (`docs/SPEC.md`, `tasks/`) antes de que se escribiera código.
- **Diseñé las reglas de trabajo con la IA:** roles por modelo, revisión independiente obligatoria antes de cada commit, un commit por tarea, nada de push sin mi permiso y prohibición de leer secretos.
- **Preparé el entorno:** elegí instalar Docker en lugar de cambiar la arquitectura, resolví la activación de la virtualización y de WSL en Windows, y creé el `.env` con las credenciales, que la IA nunca ve.
- **Validé el resultado a mano:** levanté base de datos, backend y frontend, comprobé la página con la API arriba y caída, y aprobé el checkpoint antes de pasar a la fase 2.

## 4. Paso a paso por tarea

### T01 — Spike de dependencias en Windows
- **Objetivo:** saber si el backend puede correr en local o hay que meterlo en Docker.
- **Contexto:** la máquina tiene Control de aplicaciones de Windows (WDAC), que ya había bloqueado antes las DLL de pandas.
- **Qué se hizo:** se instaló todo lo de SPEC §8 en un venv con Python 3.12. Un test importa cada librería y entrena TF-IDF + LogisticRegression.
- **Verificación:** 14 tests en verde, sin bloqueos de DLL.
- **Decisión:** el backend corre en local; Docker solo se usa para la base de datos.
- **Commit:** `d367fd9`.

### T02 — Esqueleto del backend
- **Objetivo:** una API mínima, configurable y probada.
- **Qué se hizo:**
  - `GET /api/v1/health`.
  - CORS restringido a `FRONTEND_URL`, con tests de cabeceras (preflight permitido y no permitido).
  - Configuración por variables de entorno con una `dataclass` y un único `.env` en la raíz.
  - `.gitignore` y `pyproject.toml` con ruff y pytest.
- **Verificación:** tests de health y CORS, ruff limpio.
- **Commits:** `14eae2c` (esqueleto) y `dd40d05` (`.env.example`). Este último lo creé yo a mano: la regla de permisos de la IA bloquea escribir archivos `.env*`, de modo que la IA nunca toca secretos.

### T04 — Esqueleto del frontend
- **Objetivo:** una página que demuestre la conexión con el backend.
- **Qué se hizo:**
  - Vite + React + React Router.
  - Cliente HTTP (`src/api/client.js`) con token en `sessionStorage`.
  - Página `Health` que muestra el estado de la API o un mensaje de error en español.
  - Tests con la API simulada.
  - La plantilla de Vite traía oxlint; se cambió a ESLint, que es lo aprobado en la spec.
- **Rechazo de la revisión:** Vite no leía el `.env` de la raíz, así que `VITE_API_URL` no llegaba al cliente. Se corrigió con `envDir: '..'` y se volvió a revisar.
- **Commit:** `2441de3`.

### T03 — Base de datos
- **Objetivo:** PostgreSQL local, migraciones y tests que no se contaminen entre sí.
- **Qué se hizo:**
  - PostgreSQL 16 en Docker Compose con healthcheck.
  - `app/db.py` (engine, sesión, `Base`) y Alembic inicializado.
  - Fixtures de pytest sobre una base `clasimail_test`: cada test corre en una transacción con rollback. Usa un savepoint para que un `commit()` del código bajo prueba no rompa el aislamiento.
  - Un test que demuestra ese aislamiento.
- **Mejora tras la revisión:** el salto de tests cuando no hay base de datos se limitó a `OperationalError`, para no ocultar errores de configuración detrás de un "skipped".
- **Commit:** `fcd3a3b`.
- **Cierre de la fase:** checkpoint en verde `e2b970a` y registro de mi revisión `a48f663`.

## 5. Problemas reales y cómo se resolvieron

| Problema | Causa | Solución |
|---|---|---|
| `uvicorn`, `pytest` y `alembic` no arrancan desde `venv\Scripts` | WDAC bloquea los `.exe` que genera pip | Usar siempre `python -m <herramienta>`. `ruff.exe` sí funciona (es el binario de ruff, no un lanzador generado por pip). Documentado en `CLAUDE.md` §7. |
| Docker Desktop no arrancaba: "Virtual Machine Platform is not enabled" | Faltaban características de Windows | Activar `VirtualMachinePlatform` y `Microsoft-Windows-Subsystem-Linux`. |
| `Enable-WindowsOptionalFeature` falló con "Clase no registrada" | El cmdlet de DISM no se pudo cargar desde PowerShell 7 | Usar `dism.exe /online /enable-feature ...` directamente. |
| Tras reiniciar, Docker decía "WSL not installed" | WSL sin instalar | `wsl --install --no-distribution` (Docker no necesita una distro). |
| Tildes rotas en un archivo | PowerShell 5.1 leyó UTF-8 sin BOM como ANSI | Se restauró el archivo con git y se editó con herramientas que respetan UTF-8. |
| Vite no veía las variables del `.env` de la raíz | Por defecto busca el `.env` dentro de `frontend/` | `envDir: '..'` en la config de Vite. Lo detectó la revisión de T04. |
| Riesgo de exponer secretos a la IA | Las variables de entorno contienen credenciales | Regla en `.claude/settings.json`: la IA no lee `.env*` ni variables de entorno. Docker Compose y la app las leen solos. |

## 6. Resultado del checkpoint

| Comprobación | Resultado |
|---|---|
| Backend: pytest | 21 tests, incluidos los de base de datos, ninguno saltado |
| Backend: ruff | Limpio |
| Frontend: Vitest | 5 tests |
| Frontend: ESLint y build | Sin errores |

Prueba de punta a punta, con la base de datos, el backend en el puerto 8000 y el frontend en el 5173:

- Con todo en marcha, la página muestra "Estado de la API: ok".
- Con el backend detenido, muestra "No se pudo conectar con la API.".

## 7. Cómo ejecutarlo

Requisitos: Python 3.11+, Node 18+, Docker Desktop. Copiar `.env.example` a `.env` y rellenar `POSTGRES_*` y `DATABASE_URL`, con el formato `postgresql+psycopg://USUARIO:CLAVE@localhost:5432/clasimail`.

Base de datos:

```powershell
docker compose up -d db
```

Backend:

```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8000
```

Frontend:

```powershell
cd frontend
npm install
npm run dev
```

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

Fase 2: autenticación. Registro, inicio de sesión con JWT, roles `admin`, `secretaria` y `usuario`, y creación de las cuentas administrativas mediante un seed. Se trabajará en la rama `feat/fase-02-auth`, con el mismo flujo de tareas, revisión independiente y un commit por tarea.

Especificación completa: [`docs/SPEC.md`](../SPEC.md).
