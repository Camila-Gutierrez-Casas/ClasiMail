# Spec: ClasiMail — V1

Estado: aprobada (2026-12-02)

> Este documento prima sobre `docs/` cuando se contradicen. Las decisiones base están en `CLAUDE.md` §3. Los cambios posteriores se hacen con delta specs (`docs/SPEC-<cambio>.md`), no editando esta spec en silencio.
> Lo marcado "(propuesta)" quedó aprobado como decisión el 2026-12-02 (ver §18).

## 1. Objetivo
### Problema
Las personas reciben un volumen alto de correo en cuentas Microsoft (Outlook, Hotmail, Microsoft 365). Clasificarlo a mano es lento y hace que lo urgente se pierda entre el ruido.

### Usuarios
Comunidad de la Universidad de Cundinamarca, extensión Facatativá, con cuentas Microsoft personales u organizativas.

### Qué es éxito
- Una persona vincula hasta 3 cuentas Microsoft, sincroniza un rango de fechas y ve sus correos ya ordenados en 6 categorías.
- Puede corregir una categoría y consultar sus correos en lenguaje natural (chatbot por reglas, sin LLM).
- Secretaria y admin ven métricas agregadas sin leer el contenido de los correos; el admin reentrena el modelo.
- La aplicación nunca guarda contraseñas de Microsoft ni escribe en el buzón.

### Roles
| Rol | Puede |
|---|---|
| `usuario` | Registrarse, vincular/desvincular cuentas, sincronizar, ver y corregir sus correos, chatbot. |
| `secretaria` | Métricas avanzadas y estado del sistema. No reentrena. No ve contenido de correos. |
| `admin` | Todo lo de secretaria + reentrenar el modelo + ver logs. |

Las cuentas `admin` y `secretaria` se crean por seed, sin registro público.

## 2. Mapa de capacidades (módulos)

| Module id | Responsabilidad | Depende de |
|---|---|---|
| `auth` | Registro, login, JWT, roles, seed de admin/secretaria. | — |
| `classifier` | Preprocesamiento, TF-IDF + LogisticRegression, carga/creación de artefactos, umbral. | — |
| `accounts` | Vincular (OAuth), listar, desvincular/revocar cuentas Microsoft; tokens cifrados y refresh. | `auth` |
| `sync` | Sincronización por fecha/rango vía Graph, dedupe, clasificación de nuevos. | `accounts`, `classifier`, `audit-log` |
| `emails` | Listado con filtros y paginación, carpetas virtuales, detalle, corrección manual, clasificar texto demo. | `auth`, `classifier` |
| `chatbot` | Consultas por reglas sobre los correos del usuario. | `emails`, `audit-log` |
| `analytics` | Métricas para secretaria/admin, estado del sistema. | `emails`, `training` |
| `training` | Reentrenamiento manual (admin) y métricas del modelo. | `classifier`, `emails` |
| `audit-log` | Registro de eventos de sincronización y chatbot. | `auth` |

**Orden de construcción:** `auth` → `classifier` → `accounts` → `audit-log` → `sync` → `emails` → `chatbot` → `training` → `analytics`.
El frontend se construye por rebanadas junto a cada módulo.

## 3. Requisitos funcionales por módulo

Todos los endpoints cuelgan de `/api/v1`. Salvo indicación, requieren `Authorization: Bearer <JWT>`.

### 3.1 `auth` (RF01, HU01 reinterpretada por la decisión de `CLAUDE.md` §3)
El login de la app es con usuario propio; Microsoft se usa solo para vincular cuentas de correo.

| Endpoint | Entrada | Salida |
|---|---|---|
| `POST /auth/register` | `{full_name, email, password}` | `201` con el usuario creado, rol `usuario`. |
| `POST /auth/login` | `{email, password}` | `{access_token, token_type, role}` |
| `GET /auth/me` | — | Usuario actual (`id`, `full_name`, `email`, `role`). |

Reglas:
- Email único, insensible a mayúsculas (se guarda en minúsculas).
- Contraseña mínima de 8 caracteres (propuesta). Hash con bcrypt.
- JWT HS256, expira en 60 min (propuesta), claims `sub = user_id` y `role`.
- Admin y secretaria se crean con `python -m app.seed`, que toma correo y contraseña de variables de entorno. No hay registro público para esos roles.
- Logout: el frontend descarta el token (sin lista negra en V1).

Criterios de aceptación:
- [ ] Registro válido crea un usuario con rol `usuario` y devuelve 201.
- [ ] Registro con email ya existente (en cualquier capitalización) devuelve 409.
- [ ] Registro con contraseña de menos de 8 caracteres devuelve 422.
- [ ] Login correcto devuelve un JWT cuyo `sub` y `role` coinciden con el usuario.
- [ ] Login con correo inexistente y con contraseña errónea devuelven el mismo 401 y el mismo mensaje.
- [ ] Un token expirado o manipulado devuelve 401.
- [ ] Un `usuario` que llama a `/admin/*` recibe 403; una `secretaria` que llama a `/admin/retrain-model` recibe 403.
- [ ] `python -m app.seed` crea admin y secretaria una sola vez (idempotente) y no imprime contraseñas.

### 3.2 `classifier` (RF05, HU05)
- Categorías fijas: `trabajo`, `educacion`, `urgente`, `salud`, `spam`, `otros`.
- Texto de entrada = `subject + " " + body`.
- `preprocess_text`: minúsculas, quitar HTML, URLs, correos y números y signos, quitar tildes, quitar stopwords en español (lista propia en el repo, propuesta; sin NLTK).
- `classify_email(subject, body)` → `(category, confidence)` con `confidence = max(predict_proba)`. Si `confidence < 0.30` ⇒ `category = "otros"`.
- Artefactos en `backend/app/ml/artifacts/` (no se commitean): `model.joblib`, `vectorizer.joblib`, `metrics.json` (versión, fecha, métricas).
- `load_model_and_vectorizer()` carga los artefactos en memoria.
- `ensure_model_artifacts()`: si no existen, entrena desde el CSV base.
- `model_version` = fecha-hora de entrenamiento, formato `YYYYMMDDTHHMMSS` (ej. `20261202T153000`).
- Dataset base: CSV con columnas `subject, body, category` en `backend/data/base_dataset.csv`. **Origen pendiente** (pregunta abierta 1): debe ser sintético o anonimizado, nunca correos reales.

Criterios de aceptación:
- [ ] `preprocess_text` elimina HTML, URLs, correos, números, signos y tildes, y es idempotente.
- [ ] `preprocess_text("")` devuelve cadena vacía sin error.
- [ ] `classify_email` devuelve una categoría de las 6 y una confianza en [0, 1].
- [ ] Con confianza < 0.30 la categoría devuelta es `otros`; con 0.30 exacto se conserva la predicha.
- [ ] Si no hay artefactos, `ensure_model_artifacts()` los crea desde el CSV base.
- [ ] Si hay artefactos, `ensure_model_artifacts()` no reentrena.
- [ ] `GET /categories` devuelve las 6 categorías desde la constante única.

### 3.3 `accounts` (RF02, RF10, HU02, HU10)
| Endpoint | Función |
|---|---|
| `GET /microsoft/connect` | Devuelve `{authorization_url}`. Flujo authorization code, tenant `common`, scopes `Mail.Read User.Read offline_access`. |
| `GET /microsoft/callback?code&state` | Canjea `code` por tokens, obtiene el correo con `GET /me`, guarda o reactiva `linked_account`, redirige a `/dashboard?linked=ok` o `?linked=error`. Sin JWT (lo invoca Microsoft). |
| `GET /accounts` | Lista las cuentas del usuario. |
| `DELETE /accounts/{id}` | Revoca a nivel de app. |

Reglas:
- `state` es un JWT corto firmado que lleva `user_id`, para ligar el callback al usuario.
- Máximo 3 cuentas activas por usuario (409 si se excede). La misma cuenta no se duplica para el mismo usuario.
- Revocar: borra los tokens cifrados y pone `is_active = false`; los correos ya sincronizados se conservan (propuesta). Revocar el consentimiento en Microsoft lo hace la usuaria en su cuenta Microsoft; la UI lo explica.
- Tokens cifrados con Fernet (`cryptography`), clave `TOKEN_ENCRYPTION_KEY`.
- Refresh automático si el access token expiró. Si el refresh falla, la cuenta queda `is_active = false` y se pide reconectar.
- Nunca se piden ni guardan contraseñas de Microsoft.

Criterios de aceptación:
- [ ] `connect` devuelve una URL con los 3 scopes exactos, `state` firmado y la redirect URI configurada.
- [ ] El callback con `state` inválido o expirado redirige con `linked=error` y no crea nada.
- [ ] El callback válido crea la cuenta con tokens cifrados (el valor en BD no es el token en claro).
- [ ] Vincular una cuarta cuenta activa devuelve 409.
- [ ] Vincular otra vez la misma cuenta la reactiva y no crea fila nueva.
- [ ] `DELETE` de una cuenta ajena devuelve 404.
- [ ] `DELETE` deja `is_active = false`, tokens vacíos y conserva sus correos.
- [ ] Con token expirado el servicio refresca y guarda los tokens nuevos.
- [ ] Si el refresh falla, la cuenta queda inactiva.

### 3.4 `sync` (RF03, RF04, RF09, HU03, HU04, HU09)
`POST /emails/sync/{account_id}` con `{date_from, date_to}`. `date_to` es opcional; si solo hay `date_from` se sincroniza ese día.

Reglas:
- La cuenta debe ser del usuario y estar activa; si no, 404.
- Graph: `GET /me/messages` con `$filter` por `receivedDateTime` dentro del rango, `$select=id,subject,from,receivedDateTime,hasAttachments,body,bodyPreview`, `$top=50`, siguiendo `@odata.nextLink` hasta el final. Cabecera `Prefer: outlook.body-content-type="text"`.
- Dedupe por `(linked_account_id, graph_message_id)`: solo los nuevos se clasifican y guardan.
- Respuesta `{synced, skipped_duplicates}`.
- Cada ejecución registra un evento en `audit-log` (ok o error).
- Rango máximo de 31 días por petición (propuesta); si se excede, 422.
- Si Graph falla, 502 y evento de error en el log.

Criterios de aceptación:
- [ ] Una sincronización con 120 mensajes simulados en 3 páginas guarda los 120.
- [ ] Repetir la misma sincronización devuelve `synced = 0` y `skipped_duplicates = 120`, sin filas nuevas.
- [ ] Los correos guardados traen `predicted_category`, `confidence`, `original_category = predicted_category` y `was_corrected = false`.
- [ ] Cuenta de otro usuario o inactiva devuelve 404.
- [ ] `date_to < date_from` devuelve 422; rango > 31 días devuelve 422 (propuesta).
- [ ] Un fallo de Graph devuelve 502 y deja un evento `sync` con estado `error`.
- [ ] Una sincronización correcta deja un evento `sync` con estado `ok`, `account_id` y `synced`.

### 3.5 `emails` (RF06, HU06)
| Endpoint | Función |
|---|---|
| `GET /emails` | Listado con filtros y paginación. |
| `GET /emails/folders` | Conteo por categoría (carpetas virtuales). |
| `GET /emails/{id}` | Detalle; 404 si no es del usuario. |
| `PUT /emails/{id}/category` | Corrección manual. |
| `POST /emails/classify` | Clasifica un texto de prueba (`EmailClassifyIn`). |
| `GET /categories` | Lista de categorías válidas (público autenticado). |

Filtros de `GET /emails`: `category`, `account_id`, `sender` (contiene), `date_from`, `date_to`, `has_attachments`, `q` (asunto o cuerpo), `page`, `page_size` (por defecto 20, máximo 100). Orden `received_at` descendente. Respuesta `{items, total, page, page_size}`.

Reglas:
- `PUT .../category {category}`: si la categoría cambia, `predicted_category = nueva`, `was_corrected = true` y `original_category` se conserva (es la predicción inicial). Si es igual a la actual, no cambia nada. Categoría inválida: 422.
- `POST /emails/classify` guarda el texto con `is_synced_from_microsoft = false` y `linked_account_id = null`, y devuelve `EmailClassifyResponse` con `model_version`. Son los correos demo que el reentrenamiento excluye.
- Un usuario solo ve sus propios correos.

Criterios de aceptación:
- [ ] Cada filtro, solo y combinado, devuelve únicamente los correos que lo cumplen.
- [ ] `page_size = 101` devuelve 422; el valor por defecto es 20.
- [ ] `total` refleja el total filtrado, no el de la página.
- [ ] `folders` devuelve las 6 categorías, con 0 cuando no hay correos.
- [ ] Un usuario no puede leer ni corregir el correo de otro (404).
- [ ] Corregir `urgente` → `trabajo` deja `predicted_category = trabajo`, `original_category = urgente`, `was_corrected = true`.
- [ ] Corregir a la misma categoría no modifica el registro.
- [ ] Corregir a una categoría inexistente devuelve 422.
- [ ] `classify` guarda el correo demo con `linked_account_id = null` y devuelve `model_version`.

### 3.6 `chatbot` (RF07, RF09, HU07)
`POST /chatbot/query {query}` → `EmailChatbotResponse {intent, applied_filters, total_results, summary, emails}` con máximo 20 correos.

Normalización: minúsculas y sin tildes.

Intenciones:

| Intención | Disparadores |
|---|---|
| `count` | "cuántos", "cuantos", "número de" |
| `help` | "ayuda", "qué puedes hacer" |
| `search` | por defecto |

Filtros detectados:

| Filtro | Se detecta con |
|---|---|
| Categoría | Nombre o sinónimos: urgentes, laborales, académicos, etc. |
| Remitente | "de <x>", "remitente <x>". Si `<x>` es una categoría o sinónimo, se toma como categoría, no como remitente ("correos de salud"). |
| Fechas | "hoy", "ayer", "esta semana", "este mes", `dd/mm/aaaa`, "entre dd/mm/aaaa y dd/mm/aaaa" |
| Adjuntos | "con adjuntos", "sin adjuntos" |
| Texto libre | "sobre <x>" o texto entre comillas, buscado en asunto y cuerpo |

Sin resultados: `summary = "No encontré correos que coincidan con tu consulta."`. Cada consulta se registra en `audit-log`.

Ejemplos (hoy = 2026-12-02):

| Consulta | `intent` | `applied_filters` |
|---|---|---|
| "¿Cuántos correos urgentes tengo?" | `count` | `{category: "urgente"}` |
| "correos de secretaria con adjuntos" | `search` | `{sender: "secretaria", has_attachments: true}` |
| "correos de salud de esta semana" | `search` | `{category: "salud", date_from: "2026-11-30", date_to: "2026-12-02"}` |
| "correos sobre \"matrícula\" ayer" | `search` | `{text: "matricula", date_from: "2026-12-01", date_to: "2026-12-01"}` |
| "ayuda" | `help` | `{}` |

Criterios de aceptación:
- [ ] Cada fila de la tabla de ejemplos produce el `intent` y los filtros indicados.
- [ ] La consulta con o sin tildes y en cualquier capitalización da el mismo resultado.
- [ ] `count` devuelve `total_results` con el total real, aunque `emails` traiga como máximo 20.
- [ ] `help` devuelve `summary` con ejemplos y `emails` vacío.
- [ ] Sin coincidencias, `summary` es el mensaje fijo y `total_results = 0`.
- [ ] Solo busca en los correos del usuario autenticado.
- [ ] Cada consulta crea un evento `chatbot` con `query`, `intent` y `total_results`.

### 3.7 `training` (RF08, HU08)
`POST /admin/retrain-model` (solo admin; 403 si no).

Reglas:
- Datos: CSV base + correos de BD con `was_corrected = true` (etiqueta humana). Propuesta: no usar predicciones sin corregir, para que el modelo no se entrene con sus propios errores (pregunta abierta 2).
- Se excluyen asuntos y cuerpos vacíos y los correos demo (`is_synced_from_microsoft = false`).
- Mínimo 10 muestras por cada una de las 6 categorías (propuesta). Si no se cumple: 422 "datos insuficientes" con el conteo por categoría.
- Split 80/20 estratificado, `random_state = 42`; `TfidfVectorizer` + `LogisticRegression(max_iter=1000)`.
- Métricas sobre el test: accuracy, precision, recall y F1 macro y por categoría, y matriz de confusión.
- Se guardan en `metrics.json` junto a los artefactos. La respuesta (`RetrainResult`) trae esas métricas y `model_version`.
- El modelo nuevo reemplaza al anterior y se recarga en memoria.

Criterios de aceptación:
- [ ] Un `usuario` o `secretaria` recibe 403.
- [ ] Con una categoría por debajo del mínimo, responde 422 con el conteo por categoría y no toca los artefactos.
- [ ] Con datos suficientes, responde con accuracy, P/R/F1 y matriz de confusión de 6×6.
- [ ] Tras reentrenar, `metrics.json` y `model_version` cambian y `classify_email` usa el modelo nuevo sin reiniciar.
- [ ] Los correos demo y los vacíos no entran al dataset.
- [ ] Con la misma entrada y `random_state = 42`, las métricas son reproducibles.

### 3.8 `analytics` (HU08, casos de uso de secretaria)
| Endpoint | Rol | Contenido |
|---|---|---|
| `GET /admin/stats` | secretaria, admin | Ver lista abajo. |
| `GET /admin/system-status` | secretaria, admin | Estado de BD, modelo cargado, `model_version`, fecha del último entrenamiento. |

`/admin/stats` devuelve:
- total de correos y distribución por categoría;
- correos por cuenta Microsoft y por usuario (solo conteos);
- confianza promedio y correos con baja confianza (`confidence < 0.30`);
- número y % de correcciones;
- matriz de confusión del último entrenamiento (de `metrics.json`);
- matriz de correcciones (`original_category` vs `predicted_category` de los corregidos).

Reglas: secretaria y admin no ven el contenido de los correos (ni asunto, ni cuerpo, ni remitente). Solo el admin ve el botón de reentrenar.

Criterios de aceptación:
- [ ] Los conteos coinciden con un conjunto de correos de prueba conocido.
- [ ] La respuesta no contiene `subject`, `body` ni `sender` de ningún correo.
- [ ] Con 0 correos no hay división por cero (porcentajes en 0).
- [ ] Un `usuario` recibe 403 en ambos endpoints.
- [ ] Sin `metrics.json`, la matriz de entrenamiento viene `null` y no falla.
- [ ] `system-status` informa BD y modelo cargado.

### 3.9 `audit-log` (RF09, HU09)
- Tabla `event_logs`. Eventos `sync` (estado ok/error, `account_id`, `synced`, mensaje de error) y `chatbot` (`query`, `intent`, `total_results`).
- Nunca se guardan cuerpos de correo en el log.
- Lectura: `GET /admin/logs` paginado, solo admin (propuesta, pregunta abierta 10).

Criterios de aceptación:
- [ ] Un evento `sync` ok y uno de error quedan registrados con el detalle esperado.
- [ ] Un evento `chatbot` queda registrado por cada consulta.
- [ ] Ningún `detail` contiene asunto ni cuerpo de correos.
- [ ] `GET /admin/logs` devuelve 403 a quien no es admin y pagina por `page` y `page_size`.

## 4. Modelo de datos

Es el MER corregido. Migraciones con Alembic.

### `roles`
| Columna | Tipo | Restricciones |
|---|---|---|
| `id` | int | PK |
| `name` | text | UNIQUE; `admin` \| `secretaria` \| `usuario` |

### `users`
| Columna | Tipo | Restricciones |
|---|---|---|
| `id` | int | PK |
| `full_name` | text | NOT NULL |
| `email` | text | UNIQUE, NOT NULL, en minúsculas |
| `password_hash` | text | NOT NULL |
| `role_id` | int | FK → `roles.id`, NOT NULL |
| `created_at` | timestamptz | NOT NULL, default now |

### `linked_accounts`
| Columna | Tipo | Restricciones |
|---|---|---|
| `id` | int | PK |
| `user_id` | int | FK → `users.id`, NOT NULL |
| `account_email` | text | NOT NULL |
| `access_token_enc` | text | NULL tras revocar (cifrado Fernet) |
| `refresh_token_enc` | text | NULL tras revocar (cifrado Fernet) |
| `token_expires_at` | timestamptz | NULL |
| `is_active` | bool | NOT NULL, default true |
| `created_at` | timestamptz | NOT NULL, default now |

Único `(user_id, account_email)`.

### `emails`
| Columna | Tipo | Restricciones |
|---|---|---|
| `id` | int | PK |
| `owner_user_id` | int | FK → `users.id`, NOT NULL |
| `linked_account_id` | int | FK → `linked_accounts.id`, NULL (correos demo) |
| `graph_message_id` | text | NULL (correos demo) |
| `subject` | text | NOT NULL |
| `body` | text | NOT NULL |
| `body_preview` | text | NULL |
| `sender` | text | NULL (correos demo sin remitente) |
| `source_account` | text | NULL |
| `has_attachments` | bool | NOT NULL, default false |
| `original_category` | text | NOT NULL (predicción inicial) |
| `predicted_category` | text | NOT NULL (vigente) |
| `confidence` | float | NOT NULL |
| `was_corrected` | bool | NOT NULL, default false |
| `is_synced_from_microsoft` | bool | NOT NULL |
| `received_at` | timestamptz | NOT NULL |
| `created_at` | timestamptz | NOT NULL, default now |

Restricciones e índices:
- Único `(linked_account_id, graph_message_id)`.
- Índice `(owner_user_id, predicted_category)`.
- Índice `(owner_user_id, received_at)`.

### `event_logs`
| Columna | Tipo | Restricciones |
|---|---|---|
| `id` | int | PK |
| `user_id` | int | FK → `users.id`, NULL |
| `event_type` | text | `sync` \| `chatbot` |
| `status` | text | `ok` \| `error` |
| `detail` | JSONB | sin cuerpos de correo |
| `created_at` | timestamptz | NOT NULL, default now |

### Diferencias respecto al MER original
| Cambio | Por qué |
|---|---|
| Se añade `emails.graph_message_id` | Faltaba; sin él no se puede deduplicar la sincronización. |
| `password` → `password_hash` | No se guardan contraseñas en claro. |
| `access_token` en texto plano → `access_token_enc` + `refresh_token_enc` | RNF de seguridad; el refresh token permite renovar sin pedir login. |
| Se añaden `has_attachments`, `body_preview` y `users.full_name` | Filtros de adjuntos, vista previa y datos de UI. |
| Se añade `event_logs` | Cubre RF09/HU09 (logs de sincronización y chatbot). |
| `linked_account_id` y `graph_message_id` admiten NULL | Los correos demo no vienen de Microsoft. |

## 5. Contratos (schemas Pydantic)

Formato `campo: tipo`. Pydantic v2.

| Schema | Campos |
|---|---|
| `RegisterIn` | `full_name: str`, `email: EmailStr`, `password: str (min 8)` |
| `LoginIn` | `email: EmailStr`, `password: str` |
| `TokenOut` | `access_token: str`, `token_type: str = "bearer"`, `role: str` |
| `LinkedAccountOut` | `id: int`, `account_email: str`, `is_active: bool`, `created_at: datetime` |
| `SyncRequest` | `date_from: date`, `date_to: date \| None` |
| `SyncResult` | `synced: int`, `skipped_duplicates: int` |
| `EmailClassifyIn` | `subject: str`, `body: str`, `sender: str \| None` |
| `EmailOut` | `id`, `subject`, `body`, `body_preview`, `sender`, `source_account`, `predicted_category`, `confidence: float`, `is_synced_from_microsoft: bool`, `received_at`, y respecto al diagrama de clases se añaden `has_attachments: bool`, `original_category: str`, `was_corrected: bool` |
| `EmailClassifyResponse` | `email: EmailOut`, `model_version: str` |
| `EmailCategoryUpdate` | `category: str` (una de las 6) |
| `EmailPage` | `items: list[EmailOut]`, `total: int`, `page: int`, `page_size: int` |
| `EmailChatbotQuery` | `query: str` |
| `EmailChatbotResponse` | `intent: str`, `applied_filters: dict`, `total_results: int`, `summary: str`, `emails: list[EmailOut]` |
| `StatsOut` | `total_emails`, `by_category`, `by_account`, `by_user`, `avg_confidence`, `low_confidence_count`, `corrections_count`, `corrections_pct`, `training_confusion_matrix`, `corrections_matrix` |
| `RetrainResult` | `model_version: str`, `accuracy: float`, `precision_macro`, `recall_macro`, `f1_macro`, `per_category: dict`, `confusion_matrix: list[list[int]]`, `samples: dict[str, int]` |

### Errores
Formato estándar de FastAPI: `{"detail": "..."}` con mensajes en español.

| Código | Cuándo |
|---|---|
| 400 | Petición mal formada que no es de validación (ej. `code` de OAuth ausente). |
| 401 | Sin token, token inválido/expirado o credenciales erróneas. |
| 403 | Rol insuficiente. |
| 404 | Recurso inexistente o que pertenece a otro usuario. |
| 409 | Email duplicado; límite de 3 cuentas. |
| 422 | Validación de entrada; datos insuficientes para reentrenar. |
| 502 | Falla Microsoft Graph o el canje de tokens. |

## 6. Frontend

React + Vite + React Router. Textos de UI en español.

| Pantalla | Contenido |
|---|---|
| Registro | Formulario `full_name`, email, contraseña. |
| Login | Único para todos los roles; redirige según el rol. |
| Dashboard usuario | Cuentas vinculadas (conectar, sincronizar con selector de fecha o rango, desvincular); carpetas virtuales con conteo; tabla de correos con filtros y paginación; modal de detalle con corrección de categoría; panel de chatbot. |
| Dashboard secretaria | Métricas y gráficos (distribución, por cuenta y usuario, matrices, correcciones, estado del sistema). |
| Dashboard admin | Lo de secretaria + botón de reentrenar + estado del sistema + logs. |

Decisiones de frontend:
- Token JWT en `sessionStorage` (propuesta).
- Gráficos con `recharts` (propuesta, dependencia nueva).
- Responsive desde 360 px, Chrome y Edge, sin animaciones pesadas.
- Rutas protegidas por rol; un rol sin permiso es redirigido a su dashboard.
- Variable `VITE_API_URL` para la URL del backend.

## 7. Requisitos no funcionales (verificables)

| Área | Requisito | Cómo se verifica |
|---|---|---|
| Rendimiento | Sincronizar y clasificar un lote piloto de 100 correos nuevos en ≤ 60 s (propuesta de definición de "lote estándar"). | Prueba con Graph simulado y cronómetro. |
| Rendimiento | Listado paginado en ≤ 1 s con 10 000 correos en BD (propuesta). | Prueba de carga con datos generados. |
| Seguridad | HTTPS en producción; scopes mínimos; tokens cifrados; JWT con expiración; contraseñas con bcrypt. | Revisión + tests de `auth` y `accounts`. |
| Seguridad | CORS solo al origen de `FRONTEND_URL`. | Test de cabeceras. |
| Seguridad | Sin secretos en el repo; solo `.env.example` con nombres. | Revisión del diff antes de cada commit. |
| Calidad | Quality Gate de SonarCloud aprobado. | Informe de SonarCloud. |
| Calidad | Cobertura ≥ 80 % en backend (propuesta). | `pytest --cov=app`. |
| Calidad | `ruff` y ESLint sin errores. | `ruff check .`, `npm run lint`. |
| Modularidad | Categorías definidas en un solo lugar (constante en backend, expuesta por `GET /categories`). | Búsqueda en el código; test de `GET /categories`. |
| Modularidad | Cambiar el algoritmo solo toca `classifier` y `training`. | Revisión de diff del cambio. |
| Compatibilidad | Chrome y Edge, desde 360 px. | Revisión manual. |
| Escala | Estable desde bandejas pequeñas hasta miles de correos (Graph y listados paginados). | Tests de paginación. |

## 8. Tech stack

Sin versiones exactas: se fijan en `requirements.txt` y `package.json` al crear el código.

| Capa | Tecnologías |
|---|---|
| Backend | Python 3.11+, FastAPI, SQLAlchemy 2, Alembic, Pydantic v2, psycopg, scikit-learn, joblib, httpx (OAuth y Graph, sin MSAL), PyJWT, bcrypt, cryptography, python-dotenv (carga el `.env` de la raíz) |
| Pruebas y lint backend | pytest, pytest-cov, ruff |
| Frontend | Node 18+, React, Vite, React Router |
| Pruebas y lint frontend | Vitest, Testing Library, ESLint |
| Base de datos | PostgreSQL 16 en Docker Compose |

Añadir una dependencia fuera de esta tabla requiere aprobación (§14). `recharts` está aprobado para los gráficos (§18 punto 9).

## 9. Variables de entorno (solo nombres)

| Variable | Uso |
|---|---|
| `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` | Credenciales del contenedor `db` de Docker Compose. |
| `DATABASE_URL` | Conexión a PostgreSQL. |
| `JWT_SECRET` | Firma de JWT. |
| `JWT_EXPIRE_MINUTES` | Vida del JWT. |
| `TOKEN_ENCRYPTION_KEY` | Clave Fernet para los tokens de Microsoft. |
| `MS_CLIENT_ID` | App registrada en Entra ID. |
| `MS_CLIENT_SECRET` | Secreto de la app. |
| `MS_TENANT` | Tenant (por defecto `common`). |
| `MS_REDIRECT_URI` | Redirect URI del callback. |
| `FRONTEND_URL` | Origen permitido por CORS y destino de redirección. |
| `SEED_ADMIN_EMAIL`, `SEED_ADMIN_PASSWORD` | Cuenta admin del seed. |
| `SEED_SECRETARIA_EMAIL`, `SEED_SECRETARIA_PASSWORD` | Cuenta secretaria del seed. |
| `VITE_API_URL` | (frontend) URL base de la API. |

Un único `.env` en la raíz del repo (lo leen el backend vía `python-dotenv` y Docker Compose); se documentan en `.env.example`, también en la raíz, sin valores reales. `VITE_API_URL` es opcional (por defecto `http://localhost:8000/api/v1`). Nadie las lee en sesión (§14).

## 10. Estructura del proyecto

```
backend/
  app/
    main.py        # crea la app, CORS, routers
    config.py      # settings desde variables de entorno
    db.py          # engine, sesión, get_db
    models/        # modelos SQLAlchemy (sin lógica)
    schemas/       # schemas Pydantic
    routers/       # HTTP, validación y dependencias de auth/rol
    services/      # lógica de negocio (EmailService, MicrosoftGraphService, ModelTrainingService)
    ml/            # Classifier y artefactos
    seed.py        # alta de admin y secretaria
  alembic/         # migraciones
  data/            # base_dataset.csv
  tests/           # pytest
frontend/
  src/
    pages/         # una por pantalla
    components/    # piezas reutilizables
    api/           # cliente HTTP
    hooks/         # (si hacen falta)
    **/*.test.jsx  # Vitest junto al código
docker-compose.yml # servicio db (raíz)
docs/              # documentación, SPEC.md, PROGRESO.md
```

## 11. Comandos

Los de `CLAUDE.md` §7 más los siguientes. Se verifican al crear el código.

```powershell
# Backend
cd backend; python -m venv venv; .\venv\Scripts\activate; pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
alembic upgrade head
alembic revision --autogenerate -m "descripcion"
python -m app.seed
ruff check .
ruff format .
pytest --cov=app

# Frontend
cd frontend; npm install; npm run dev
npm run lint
npm run test
npm run build

# Base de datos
docker compose up -d db
```

## 12. Estilo de código

Ejemplo: router delgado que usa `Depends(get_current_user)` y delega al service.

```python
# routers/emails.py
@router.put("/emails/{email_id}/category", response_model=EmailOut)
def update_category(
    email_id: int,
    body: EmailCategoryUpdate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return EmailService(db).update_email_category(user.id, email_id, body.category)

# services/email_service.py
def update_email_category(self, user_id: int, email_id: int, category: str) -> Email:
    email = self.db.get(Email, email_id)
    if email is None or email.owner_user_id != user_id:
        raise HTTPException(404, "Correo no encontrado")
    if category != email.predicted_category:
        email.predicted_category = category
        email.was_corrected = True
    self.db.commit()
    return email
```

Convenciones:
- Identificadores de código en inglés; mensajes al usuario, docs y commits en español.
- Routers delgados: validan y delegan. La lógica vive en `services`.
- Sin lógica en los modelos; son solo tablas.
- La categoría se valida contra la constante única de categorías.
- Cambio mínimo que resuelva la tarea (norma `ponytail`).

## 13. Estrategia de pruebas

### Infraestructura
- `pytest` contra PostgreSQL de pruebas (servicio `db` de Docker, base `clasimail_test`); cada test corre en transacción o con tablas limpias.
- Graph y OAuth se sustituyen con un fake de `MicrosoftGraphService` inyectado por dependencia (`app.dependency_overrides`). No hay llamadas reales a Microsoft.
- El `classifier` se prueba con un dataset mínimo de fixture, no con el CSV base.
- Frontend: Vitest + Testing Library, un archivo de pruebas por pantalla, con la API simulada.

### Niveles
- **Unitarias:** `preprocess_text`, parser del chatbot, regla de corrección, umbral 0.30, cifrado/descifrado de tokens.
- **Integración por endpoint** (`TestClient`): cada fila de §3 con su caso feliz y sus errores (401, 403, 404, 409, 422, 502).
- **Frontend:** render, flujos y errores de cada pantalla.

### Mínimo por módulo
| Módulo | Cubre como mínimo |
|---|---|
| `auth` | Registro, duplicado, login ok y fallido, token expirado, 403 por rol, seed idempotente. |
| `classifier` | Preprocesamiento, umbral, creación de artefactos, categorías válidas. |
| `accounts` | URL de conexión, callback válido e inválido, límite de 3, cifrado, refresh, revocación. |
| `sync` | Paginación de Graph, dedupe, cuenta ajena, errores de rango, 502, eventos de log. |
| `emails` | Filtros, paginación, aislamiento entre usuarios, corrección, correo demo. |
| `chatbot` | Los ejemplos de §3.6, sin resultados, `count`, `help`, sin tildes. |
| `training` | 403, datos insuficientes, métricas, exclusión de demo y vacíos, recarga del modelo. |
| `analytics` | Conteos, ausencia de contenido de correos, división por cero, 403. |
| `audit-log` | Eventos de sync y chatbot, sin cuerpos, acceso solo admin. |
| Frontend | Registro, Login y redirección por rol, Dashboard usuario (sincronizar, filtrar, corregir, chatbot), dashboards de secretaria y admin. |

## 14. Límites

### Siempre
- Seguir `CLAUDE.md` §1: invocar `ponytail` en toda tarea de código; delegar según el rol de cada modelo.
- Commit al terminar cada sección de una fase, en una rama de la fase (nunca en `main`), con mensaje en español.
- Tests y lint pasando antes de cada commit.
- Registrar la sección terminada en `docs/PROGRESO.md` dentro del mismo commit.
- Convertir los PDF con markitdown antes de leerlos.

### Preguntar primero
- Cambiar el esquema de BD fuera de lo especificado.
- Añadir dependencias no listadas en §8.
- Cambiar los scopes de Graph.
- Cambiar las categorías o el umbral de confianza.
- Tocar CI.
- Hacer `push`.

### Nunca
- Leer `.env*` o variables de entorno, ni imprimir secretos.
- Commitear secretos, tokens, modelos `.joblib` ni datasets con correos reales.
- Guardar contraseñas de Microsoft.
- Mostrar contenido de correos a secretaria o admin.
- Escribir en el buzón de Microsoft (mover, marcar, borrar).
- Copiar datos personales de `docs/` a código, commits o documentación.

## 15. Criterios de éxito V1

- [ ] Todos los criterios de aceptación de §3 pasan como tests automatizados.
- [ ] Demo de punta a punta: registro → vincular cuenta → sincronizar un rango → ver carpetas → corregir una categoría → consultar el chatbot → la secretaria ve métricas → el admin reentrena.
- [ ] Los RNF de §7 están medidos y cumplen (rendimiento, cobertura, lint).
- [ ] SonarCloud aprueba el Quality Gate.
- [ ] No hay secretos ni datasets con correos reales en el repositorio.
- [ ] `docs/PROGRESO.md` refleja todas las secciones terminadas.

## 16. Fuera de alcance (diferido a V2)

| Elemento | Motivo |
|---|---|
| Acciones sobre el buzón (mover, marcar leído/no leído, eliminar) | Requieren `Mail.ReadWrite` y contradicen "permisos mínimos". |
| Reentrenamiento automático | V1 es manual y solo admin, para controlar la calidad del modelo. |
| Categorías personalizadas | Las 6 categorías son fijas por decisión de la usuaria. |
| Gmail u otros proveedores | V1 se limita a Microsoft Graph. |
| Modelos de deep learning | TF-IDF + regresión logística cubre el alcance y es explicable. |
| Notificaciones y priorización | No están en los requerimientos de V1. |
| Despliegue en Azure/producción | V1 corre en entorno local con Docker. |
| Revocación del consentimiento en Microsoft vía API | En V1 la usuaria lo hace en su cuenta Microsoft. |
| Lista negra de JWT y refresh tokens de la app | El logout descarta el token en el cliente; la expiración corta limita el riesgo. |
| Verificación de correo y recuperación de contraseña | Requieren envío de correo y no están en los requerimientos de V1. |

## 17. Contradicciones resueltas en los documentos

| Tema | Qué dicen los documentos | Decisión |
|---|---|---|
| Categorías | Versiones con "Estudiante" y "Personal", otras con 5 o 6 categorías. | 6 fijas: `trabajo`, `educacion`, `urgente`, `salud`, `spam`, `otros`. |
| Login (HU01) | Iniciar sesión con Microsoft vs usuario propio en MER, manual y casos de uso. | Usuario propio + JWT; Microsoft solo para vincular correo. |
| Número de cuentas | "Mínimo 3" vs "hasta 3". | De 1 a 3 cuentas por usuario. |
| Métricas | Unos piden accuracy + matriz, otros precision/recall/F1. | Se calculan todas. |
| Acciones sobre correos | Unas secciones las describen como actuales, otras como futuras. | V2; V1 es solo lectura. |
| Python | Manual dice 3.10, requerimientos 3.11. | 3.11+. |
| MER | Sin `graph_message_id` y con token en texto plano. | Se añade `graph_message_id`; tokens cifrados con refresh. |
| Docker | Opcional en unos documentos, recomendado en otros. | BD en Docker Compose. |
| Métricas del artículo (98.88 %, SVC, Random Forest) | Presentadas como resultado del proyecto. | No son del clasificador de correos; no se usan. |
| Umbral de baja confianza | Sin valor numérico. | `confidence < 0.30` ⇒ `otros`. |
| "Suficientes datos" para reentrenar | Sin valor. | Propuesta: 10 muestras por categoría. |

## 18. Decisiones sobre las preguntas abiertas

Aprobadas por la usuaria el 2026-12-02, que delegó en Claude elegir la mejor opción. Rige la propuesta de cada punto.

1. **Origen del dataset base CSV.** Decisión: dataset sintético en español escrito para el proyecto (`backend/data/base_dataset.csv`), con al menos 30 ejemplos por categoría y variedad de estilos. Nunca correos reales. Se crea al empezar el módulo `classifier`.
2. **Datos de reentrenamiento.** ¿Solo correos corregidos (propuesta) o también las predicciones sin corregir?
3. **Cuerpo del correo.** ¿Guardar el cuerpo completo (necesario para clasificar y para la búsqueda del chatbot) o solo la vista previa (RF04 menciona vista previa; hay un tema de privacidad)? Propuesta: cuerpo completo en texto plano.
4. **Tipo de cuentas en Entra ID.** Personales + organizativas (tenant `common`, propuesta) o solo organizativas de la universidad.
5. **Lote piloto.** Propuesta: 100 correos nuevos en ≤ 60 s.
6. **Mínimo para reentrenar.** Propuesta: 10 muestras por categoría.
7. **Seguridad de credenciales.** Propuesta: JWT con expiración de 60 min y contraseña mínima de 8 caracteres.
8. **Desvincular cuenta.** ¿Conservar sus correos (propuesta) o borrarlos?
9. **Gráficos.** Propuesta: `recharts` como dependencia nueva.
10. **Logs.** ¿Visibles para el admin en la UI (propuesta) o solo en BD?
11. **Otras propuestas.** Rango máximo de sincronización de 31 días, stopwords propias sin NLTK, cobertura ≥ 80 %, JWT en `sessionStorage`, listado ≤ 1 s con 10 000 correos y revocación que conserva los correos.
