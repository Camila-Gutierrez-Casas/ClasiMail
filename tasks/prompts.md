# Prompts para sesiones nuevas (una por fase)

Úsalos en orden: cada fase depende de la anterior. Abre una sesión nueva en `C:\DEV\ClasiMail`, pega el prompt de la fase y espera el checkpoint antes de pasar a la siguiente.

Antes de la fase 1: fusiona `docs/spec` en `main` (o deja que la fase 1 parta de `docs/spec`, como dice su prompt).

---

## Fase 1 — Fundaciones (T01–T04)

```
Implementa la Fase 1 (Fundaciones) de ClasiMail: tareas T01–T04 de tasks/todo.md.

Contexto: lee CLAUDE.md (normas obligatorias), docs/SPEC.md (fuente de verdad) y tasks/plan.md. Sigue la orquestación de CLAUDE.md §1.1 (Opus decide y revisa, Sonnet escribe código, Haiku lee) y usa ponytail en cada tarea.

Rama: crea feat/fase-01-fundaciones desde docs/spec (o desde main si docs/spec ya está fusionada).

Orden: T01 primero y sola. Es un spike: instala las dependencias de SPEC §8 en un venv con el Python de $env:LOCALAPPDATA\Programs\Python\Python312 y comprueba que el Control de aplicaciones de Windows no bloquea ninguna DLL (ya bloqueó las de pandas). Si algo se bloquea, detente, explícame qué falló y propón pasar el backend a Docker antes de seguir. Si todo pasa: T02 → T03, y T04 en paralelo con T03.

Por cada tarea: cumple sus criterios de aceptación, ejecuta su verificación, y haz un commit propio en español con su línea en docs/PROGRESO.md. No leas .env ni variables de entorno; si necesitas un valor, pídemelo. No hagas push.
Antes de cada commit, lanza un agente Opus con contexto nuevo que revise la tarea (CLAUDE.md §1.6); solo commitea cuando responda APROBADA.

Terminado = checkpoint de la fase 1 de tasks/todo.md en verde; márcalo en tasks/todo.md y tasks/plan.md y dame un resumen con lo que debo probar yo.
```

## Fase 2 — auth (T05–T08)

```
Implementa la Fase 2 (auth) de ClasiMail: tareas T05–T08 de tasks/todo.md (SPEC §3.1, §4, §5, §6).

Contexto: lee CLAUDE.md, docs/SPEC.md, tasks/plan.md y docs/PROGRESO.md para ver qué dejó la fase 1. Orquestación de CLAUDE.md §1.1 y ponytail en cada tarea.

Rama: feat/fase-02-auth desde la rama de la fase 1 (o main si ya está fusionada).

Orden: T05 → T06 → T07; T08 (frontend) cuando T07 tenga fijado el contrato de login (puede ir en paralelo con el final de T07).

Por cada tarea: criterios de aceptación, verificación, commit propio en español y línea en docs/PROGRESO.md. Las cuentas admin/secretaria salen del seed con variables SEED_*: no leas .env; si necesito poner valores, dímelo. No hagas push.
Antes de cada commit, lanza un agente Opus con contexto nuevo que revise la tarea (CLAUDE.md §1.6); solo commitea cuando responda APROBADA.

Terminado = checkpoint de la fase 2 (registro y login desde la UI; admin y secretaria del seed entran a su dashboard). Márcalo en tasks/ y dime qué probar.
```

## Fase 3 — classifier (T09–T12)

```
Implementa la Fase 3 (classifier) de ClasiMail: tareas T09–T12 de tasks/todo.md (SPEC §3.2, §3.5, §4, §18 punto 1).

Contexto: lee CLAUDE.md, docs/SPEC.md, tasks/plan.md y docs/PROGRESO.md. Orquestación de CLAUDE.md §1.1 y ponytail.

Rama: feat/fase-03-classifier desde la rama de la fase 2 (o main).

Orden: T09 y T10 en paralelo → T11 → T12.
- T09: el dataset base_dataset.csv es sintético, en español, ≥30 ejemplos variados por cada una de las 6 categorías, sin datos reales de nadie.
- T11: los tests usan tmp_path para los artefactos; nunca commitees .joblib. Anota en PROGRESO la accuracy de test obtenida; si baja de 0.70, amplía el dataset antes de cerrar la tarea.

Por cada tarea: criterios, verificación, commit propio en español y línea en PROGRESO. No leas .env. No hagas push.
Antes de cada commit, lanza un agente Opus con contexto nuevo que revise la tarea (CLAUDE.md §1.6); solo commitea cuando responda APROBADA.

Terminado = checkpoint de la fase 3 (POST /emails/classify devuelve categoría, confianza y model_version). Márcalo en tasks/ y dime qué probar.
```

## Fase 4 — accounts (T13–T16)

```
Implementa la Fase 4 (accounts: vincular cuentas Microsoft) de ClasiMail: tareas T13–T16 de tasks/todo.md (SPEC §3.3).

Contexto: lee CLAUDE.md, docs/SPEC.md, tasks/plan.md y docs/PROGRESO.md. Orquestación de CLAUDE.md §1.1 y ponytail.

Rama: feat/fase-04-accounts desde la rama de la fase 3 (o main).

Orden: T13 y T14 en paralelo → T15 → T16 (T16 puede empezar con la API simulada en cuanto el contrato de T15 esté fijado).
- OAuth y Graph solo con httpx (sin MSAL); scopes exactos Mail.Read User.Read offline_access; tenant common.
- Tokens cifrados con Fernet; nunca en claro en BD ni en logs.
- Tests con httpx.MockTransport y el fake de tests/fakes.py: ninguna llamada real a Microsoft.

Por cada tarea: criterios, verificación, commit propio en español y línea en PROGRESO. No leas .env. No hagas push.
Antes de cada commit, lanza un agente Opus con contexto nuevo que revise la tarea (CLAUDE.md §1.6); solo commitea cuando responda APROBADA.

Para el checkpoint necesito registrar la app en Entra ID: dame los pasos exactos (tipo de cuenta, redirect URI http://localhost:8000/api/v1/microsoft/callback, permisos delegados) y los nombres de variables que debo poner en .env. Terminado = checkpoint de la fase 4 (vincular y desvincular una cuenta real).
```

## Fase 5 — audit-log y sync (T17–T21)

```
Implementa la Fase 5 (audit-log y sincronización) de ClasiMail: tareas T17–T21 de tasks/todo.md (SPEC §3.4, §3.9, §7).

Contexto: lee CLAUDE.md, docs/SPEC.md, tasks/plan.md y docs/PROGRESO.md. Orquestación de CLAUDE.md §1.1 y ponytail.

Rama: feat/fase-05-sync desde la rama de la fase 4 (o main).

Orden: T17 y T18 en paralelo → T19 → T20 y T21 en paralelo.
- Graph solo lectura (GET), paginación con @odata.nextLink, $top=50, Prefer text.
- Dedupe por (linked_account_id, graph_message_id); umbral 0.30 ⇒ otros; original_category = predicción inicial.
- event_logs nunca guarda asunto ni cuerpo.

Por cada tarea: criterios, verificación, commit propio en español y línea en PROGRESO (incluye el tiempo medido en T21). No leas .env. No hagas push.
Antes de cada commit, lanza un agente Opus con contexto nuevo que revise la tarea (CLAUDE.md §1.6); solo commitea cuando responda APROBADA.

Terminado = checkpoint de la fase 5 (sincronizar un rango real con mi cuenta y que repetir no duplique). Márcalo en tasks/ y dime qué probar.
```

## Fase 6 — emails (T22–T25)

```
Implementa la Fase 6 (listado, carpetas y corrección de correos) de ClasiMail: tareas T22–T25 de tasks/todo.md (SPEC §3.5, §6).

Contexto: lee CLAUDE.md, docs/SPEC.md, tasks/plan.md y docs/PROGRESO.md. Orquestación de CLAUDE.md §1.1 y ponytail.

Rama: feat/fase-06-emails desde la rama de la fase 5 (o main).

Orden: T22 → T23; T24 en paralelo con T23 cuando el contrato de GET /emails esté fijado; T25 al final.
- La consulta filtrada de T22 debe quedar reutilizable por el chatbot (fase 7).
- Un usuario nunca ve ni corrige correos de otro (404).

Por cada tarea: criterios, verificación, commit propio en español y línea en PROGRESO. No leas .env. No hagas push.
Antes de cada commit, lanza un agente Opus con contexto nuevo que revise la tarea (CLAUDE.md §1.6); solo commitea cuando responda APROBADA.

Terminado = checkpoint de la fase 6 (vincular → sincronizar → carpetas → filtrar → detalle → corregir). Márcalo en tasks/ y dime qué probar.
```

## Fase 7 — chatbot (T26–T28)

```
Implementa la Fase 7 (chatbot por reglas) de ClasiMail: tareas T26–T28 de tasks/todo.md (SPEC §3.6).

Contexto: lee CLAUDE.md, docs/SPEC.md, tasks/plan.md y docs/PROGRESO.md. Orquestación de CLAUDE.md §1.1 y ponytail.

Rama: feat/fase-07-chatbot desde la rama de la fase 6 (o main).

Orden: T26 → T27 → T28 (T28 puede empezar con la API simulada).
- Sin LLM: reglas puras. parse_query(query, today) recibe "hoy" por parámetro para que los tests sean deterministas.
- Si el término tras "de" es una categoría o sinónimo, es categoría, no remitente.
- Los 5 ejemplos de la tabla de SPEC §3.6 son tests obligatorios.

Por cada tarea: criterios, verificación, commit propio en español y línea en PROGRESO. No leas .env. No hagas push.
Antes de cada commit, lanza un agente Opus con contexto nuevo que revise la tarea (CLAUDE.md §1.6); solo commitea cuando responda APROBADA.

Terminado = checkpoint de la fase 7 (los 5 ejemplos responden bien desde la UI). Márcalo en tasks/ y dime qué probar.
```

## Fase 8 — training (T29–T30)

```
Implementa la Fase 8 (reentrenamiento del modelo) de ClasiMail: tareas T29–T30 de tasks/todo.md (SPEC §3.7).

Contexto: lee CLAUDE.md, docs/SPEC.md, tasks/plan.md y docs/PROGRESO.md. Orquestación de CLAUDE.md §1.1 y ponytail.

Rama: feat/fase-08-training desde la rama de la fase 7 (o main).

Orden: T29 → T30.
- Datos: CSV base + solo correos con was_corrected = true; excluye demo (is_synced_from_microsoft = false) y vacíos.
- Mínimo 10 por categoría; si no, 422 con el conteo y sin tocar artefactos.
- Split 80/20 estratificado, random_state=42; métricas completas; recarga del modelo en memoria sin reiniciar.
- Los tests usan tmp_path: nunca pisan los artefactos reales.

Por cada tarea: criterios, verificación, commit propio en español y línea en PROGRESO. No leas .env. No hagas push.
Antes de cada commit, lanza un agente Opus con contexto nuevo que revise la tarea (CLAUDE.md §1.6); solo commitea cuando responda APROBADA.

Terminado = checkpoint de la fase 8 (el admin reentrena por API y model_version cambia). Márcalo en tasks/ y dime qué probar.
```

## Fase 9 — analytics y paneles (T31–T34)

```
Implementa la Fase 9 (métricas y paneles de secretaria y admin) de ClasiMail: tareas T31–T34 de tasks/todo.md (SPEC §3.8, §3.9, §6).

Contexto: lee CLAUDE.md, docs/SPEC.md, tasks/plan.md y docs/PROGRESO.md. Orquestación de CLAUDE.md §1.1 y ponytail.

Rama: feat/fase-09-analytics desde la rama de la fase 8 (o main).

Orden: T31 y T32 en paralelo → T33 → T34.
- Privacidad: ninguna respuesta de /admin/* incluye subject, body ni sender (hay test que lo comprueba).
- recharts está aprobado para los gráficos.
- El botón de reentrenar solo existe para admin.

Por cada tarea: criterios, verificación, commit propio en español y línea en PROGRESO. No leas .env. No hagas push.
Antes de cada commit, lanza un agente Opus con contexto nuevo que revise la tarea (CLAUDE.md §1.6); solo commitea cuando responda APROBADA.

Terminado = checkpoint de la fase 9 (la secretaria ve métricas; el admin reentrena y ve el nuevo model_version). Márcalo en tasks/ y dime qué probar.
```

## Fase 10 — cierre (T35–T37)

```
Implementa la Fase 10 (cierre) de ClasiMail: tareas T35–T37 de tasks/todo.md (SPEC §7, §14, §15).

Contexto: lee CLAUDE.md, docs/SPEC.md, tasks/plan.md y docs/PROGRESO.md. Orquestación de CLAUDE.md §1.1 y ponytail.

Rama: feat/fase-10-cierre desde la rama de la fase 9 (o main).

Orden: T35 y T36 en paralelo → T37.
- T35: listado ≤ 1 s con 10 000 correos y cobertura backend ≥ 80 % con tests que prueben comportamiento real.
- T36: responsive a 360 px, accesibilidad básica, docs/DEMO.md con el guion de SPEC §15 y CLAUDE.md §7 con los comandos que de verdad funcionan.
- T37: NO toques CI ni SonarCloud sin preguntarme primero; cuando te dé permiso, dime qué secretos debo configurar yo en GitHub/SonarCloud.

Por cada tarea: criterios, verificación, commit propio en español y línea en PROGRESO. No leas .env. No hagas push.
Antes de cada commit, lanza un agente Opus con contexto nuevo que revise la tarea (CLAUDE.md §1.6); solo commitea cuando responda APROBADA.

Terminado = checkpoint final de tasks/todo.md (criterios de éxito V1 de SPEC §15). Dame el estado final y qué falta, si algo.
```
