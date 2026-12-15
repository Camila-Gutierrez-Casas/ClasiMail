# Delta spec: redirección del callback de Microsoft y límite de 3 cuentas

Fecha: 2026-12-14 · Afecta a: `docs/SPEC.md` §3.3 · Tarea: T15

## Cambio
1. `GET /microsoft/callback` redirige a `{FRONTEND_URL}/usuario?linked=ok` o `?linked=error`, no a `/dashboard`.
2. El 409 por límite de 3 cuentas activas lo devuelve `GET /microsoft/connect`. Si el límite se alcanza en el callback
   (por ejemplo, al reactivar una cuenta inactiva con 3 activas), el callback redirige con `linked=error` y no crea nada.
3. El callback también redirige con `linked=error` si falta `code` (la persona canceló el consentimiento), en vez de responder 400.

## Por qué
1. La ruta del panel de usuario en el frontend es `/usuario` (T08); `/dashboard` no existe y la ruta comodín perdería el `?linked`.
2. y 3. El callback lo abre el navegador al volver de Microsoft: una respuesta JSON (409 o 400) dejaría a la persona en una
   página de error de la API. Avisar antes, en `connect`, y redirigir siempre al panel da un mensaje en español en la UI.
