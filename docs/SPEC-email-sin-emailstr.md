# Delta spec: validación de correo sin `EmailStr`

Fecha: 2026-12-10 · Afecta a: `docs/SPEC.md` §5 (`RegisterIn`, `LoginIn`) · Tarea: T06

## Cambio
`RegisterIn.email` y `LoginIn.email` usan el tipo `Email` de `backend/app/schemas/auth.py` en lugar de `EmailStr`:
quita espacios, pasa a minúsculas y valida con una expresión regular simple (`algo@dominio.ext`). Un correo inválido devuelve 422.

## Por qué
`EmailStr` exige la dependencia `email-validator`, que no está en SPEC §8. Añadirla requiere aprobación (§14) y la validación
simple basta: la cuenta solo identifica a la persona dentro de la app; los correos de Microsoft llegan por OAuth.

## Además
La contraseña de `RegisterIn` admite como máximo 72 bytes en UTF-8 (límite de bcrypt); por encima devuelve 422 en vez de un 500.

Si en el futuro se aprueba `email-validator`, basta con cambiar el tipo `Email` por `EmailStr`.
