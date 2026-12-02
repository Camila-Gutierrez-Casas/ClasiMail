MANUAL DE USUARIO

APLICATIVO WEB DE
CLASIFICACIÓN POR

CATEGORÍAS DE CORREOS
ELECTRÓNICOS

MEDIANTE TÉCNICAS DE
MACHINE LEARNING EN

LA UNIVERSIDAD DE
CUNDINAMARCA,
EXTENSIÓN FACATATIVÁ.

MANUAL DE USUARIO

1

Tabla de contenido

1.  4

1.1 Tipos de usuario…………………………………………………………….……4

2.  Usuario: ............................................................................................................. 4

2.1  Registro. ..................................................................................................... 4

2.2  Login .......................................................................................................... 5

2.3  Dashboard principal   .................................................................................... 6

2.3.1

Visualización de correos clasificados   ..................................................... 7

2.3.2  Corrección de clasificación   .................................................................... 8

3.  Administrador .................................................................................................... 9

3.1  Login .......................................................................................................... 9

3.2  Dashboard principal   .................................................................................. 10

3.2.1  Métricas del sistema   ........................................................................... 11

3.2.2  Reentrenamiento del modelo   ............................................................... 11

4. Secretaria  ......................................................................................................... 12

4.1  Login. ........................................................................................................ 12

4.2  Dashboard principal  ................................................................................ 13

Lista de figuras.

Figura 1. Interfaz de registro ……………………………………………………………4
Figura 2. Interfaz de login usuario………………………………………………………5

2

Figura 3. Dashboard principal del usuario………………………………………………….6

Figura 4. Visualización de correos clasificados……………………………………………8

Figura 5. Corrección de categoría de correo……………………………………………….9

Figura 6. Interfaz de login administrador……………………………………………………10

Figura 7. Dashboard principal del administrador (métricas generales) ………………...11

Figura 8. Dashboard administrador (análisis avanzado) ………………………………...12

Figura 9. Interfaz de login secretaria………………………………………………………..13

Figura 10. Dashboard principal secretaria………………………………………………….14

Figura 11. Dashboard secretaria (métricas adicionales) …………………………………15

3

1.  Ingreso a la plataforma.

Para ingresar a la plataforma, se debe entrar a la dirección http://localhost:5173

sin importar el navegador.
El sistema permite el acceso mediante autenticación de usuario, garantizando la seguridad
de la información.

1.1.  El sistema cuenta con diferentes roles:

•  Usuario: Puede visualizar y gestionar sus correos electrónicos clasificados.

•  Secretaria: Puede revisar correos y corregir clasificaciones.

•  Administrador: Tiene acceso a métricas, reentrenamiento del modelo y control

del sistema.

2.  Usuario:

2.1  Registro

Como primer paso, el usuario deber pasar por el registro el cual ingresara su
nombre completo, una dirección de correo electrónico y por último una contraseña.

                 Figura 1. Interfaz Registro

1.  Campo de ingreso del nombre: Ingresa el nombre completo del usuario,

no tiene restricción de longitud y admite caracteres alfanuméricos como

letras.

2.  Campo para ingreso de correo: campo obligatorio que solo admite

correos.

4

3.  Campo para ingreso de contraseña: campo obligatorio que admite

caracteres alfanuméricos y no tiene restricción de longitud.

4.  Botón para confirmar datos y registrarse a la plataforma.

2.2  Login.

Como segundo paso, el usuario deberá pasar por un inicio de sesión donde

validará los datos y se le dará acceso a su apartado de usuario.

Figura 2. Interfaz login

5.  Campo para ingreso de correo: campo obligatorio que solo admite

correos, en este caso las credenciales y correo ya fue predeterminado

por el sistema sin posibilidad de cambio.

6.  Campo para ingreso de contraseña: campo obligatorio que admite

caracteres alfanuméricos y no tiene restricción de longitud.

7.  Botón para confirmar datos e ingresar a la plataforma dependiendo de si

estos datos son válidos o no.

5

2.3  Clasificación por categorías

2.3.1

Interfaz principal.

Una vez que el usuario este autenticado, el accede al dashboard donde

puede visualizar información general del sistema

Figura 3. Interfaz principal usuario.

En esta interfaz se puede observar

1.  La bienvenida al Dashboard principal.

6

2.  Botón para salir de la plataforma, cerrando cesión.

3.  Cuadro de texto donde indica las cuentas activas en ese momento.

4.  Cuadro de texto donde indica el total de correos procesados.

5.  Cuadro donde se muestra las cuentas con Microsoft con, un botón para conectar

cuentas de Microsoft y los otros para sincronizar los correos y otro para
desconectar la cuenta de Microsoft.

6.  Cuadro muestra la clasificación de correos con asunto, remitente,cuenta,

fecha, categoría y acción.

7.  En el lado izquierda se visualiza organizado por carpetas.

8.  Cuadro muestra la clasificación de correos con asunto, remitente, cuenta, fecha,

categoría y acción.

9.  Botón del chatbot.

2.3.2  Visualización de correos clasificados.

El sistema muestra los correos organizados en una tabla con:

•  Asunto

•  Remitente

•  Fecha

•  Categoría asignada

7

Figura 4. Interfaz principal del usuario

1.  Botón para ver detalles.

2.  Se visualizan los correos procesados en asunto, remitente, cuenta, fecha,

categoría y acción.

3.  Se visualiza a la izquierda el orden de los correos por categoría y

cada categoría es un botón.

4.  El sistema clasifica automáticamente los correos en categorías

como: Trabajo, salud, urgente, educación, spam y otros. Esta

clasificación se realiza mediante un modelo de inteligencia artificial

basado en procesamiento de texto.

2.3.3  CORRECCIÓN DE CLASIFICACIÓN

El sistema permite corregir manualmente la categoría de un correo en caso

de error. Los pasos para esto es seleccionar el correo, elegir nueva categoría y

guardar cambios. Estas correcciones se almacenan para mejorar el modelo.

8

Figura 5. Interfaz de corrección de categoria

                1. Botón para cerrar la ventana de detalles.

            2. Lista desplegable para escoger categoría.

        3. Botón para actualizar categoría.

3. ADMINISTRADOR

3.1 Login

Para ingresar al sistema, el usuario debe completar:

•  Correo electrónico o usuario

•  Contraseña

•  Botón de acceso

El sistema validará las credenciales y redirigirá al dashboard

correspondiente del administrador, estas credenciales son únicas y ya fueron

creadas internamente en el backend.

9

Figura 6. Interfaz login

1.  Botón para iniciar sesión.

2.  Campo para escribir el correo.

3.  Campo para contraseña.

3.2  Dashboard principal

Una vez autenticado, el usuario accede al dashboard donde puede

visualizar información general del sistema.

10

Figura 7. Dashboard principal de administrador

1.  Correos procesados totales en el programa.

2.  Botón de rentrenamiento del modelo.

3.  Categorías asignadas a los emails totales.

4.  Estado del sistema.

5.  Cuadro de texto de total de correos.

6.  Cuadro de texto confianza promedio.

7.  Cuadro de texto de correos con baja confianza.

8.  Cuadro de texto de correcciones echas por usuarios.

9.  Cuadro de texto donde muestra el resumen del sistema donde muestra el

porcentaje de confianza y porcentaje de corrección manual.

10. Cuadro de texto con grafico mastranto el total de correos con su clasificación.

11

Figura 8. Dashboard principal de administrador

1.  Cuadro de texto con correos por cuenta Microsoft.

2.  Cuadro de texto con correos por usuario.

3.  Matriz de confusión del sistema.

4. secretaria

4.3  Login

Para ingresar al sistema, el usuario debe completar:

•  Correo electrónico o usuario

•  Contraseña

•  Botón de acceso

El sistema validará las credenciales y redirigirá al dashboard

correspondiente del administrador, estas credenciales son únicas y ya fueron

creadas internamente en el backend.

12

Figura 9. Interfaz login

1.  Botón para iniciar sesión.

2.  Campo para escribir el correo.

3.  Campo para contraseña.

4.2 Dashboard principal

Una vez autenticado, el usuario accede al dashboard donde puede

visualizar información general del sistema.

13

Figura 10. Interfaz de secretaria

1.  Correos procesados totales en el programa.

2.  Categorías asignadas a los emails totales.

3.  Estado del sistema.

4.  Cuadro de texto de total de correos.

5.  Cuadro de texto confianza promedio.

6.  Cuadro de texto de correos con baja confianza.

7.  Cuadro de texto de correcciones echas por usuarios.

8.  Cuadro de texto donde muestra el resumen del sistema donde muestra el

porcentaje de confianza y porcentaje de corrección manual.

9.  Cuadro de texto con grafico mastranto el total de correos con su clasificación.

14

Figura 11. Interfaz de secretaria

4.  Cuadro de texto con correos por cuenta Microsoft.

5.  Cuadro de texto con correos por usuario.

6.  Matriz de confusión del sistema.

15

