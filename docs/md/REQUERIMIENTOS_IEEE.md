APLICATIVO WEB DE CLASIFICACIÓN POR CATEGORÍAS DE CORREOS
ELECTRÓNICOS MEDIANTE TÉCNICAS DE MACHINE LEARNING EN LA
UNIVERSIDAD DE CUNDINAMARCA, EXTENSIÓN FACATATIVÁ
Autor(es)
GUTIERREZ CASAS CAMILA, Estudiante Pregrado Investigador Auxiliar
Cód. 461221232
CASAS MAHECHA JANINE VALENTINA, Estudiante Pregrado Investigador
Auxiliar
Cód. 461221214
Director:
INGRID XIMENA ACOSTA MESA
FORMATO DE ESPECIFICACIÓN DE REQUERIMIENTOS SEGÚN EL
ESTÁNDAR IEEE 830
UNIVERSIDAD DE CUNDINAMARCA
FACATATIVÁ
2025/04/28
1

ÍNDICE
1. INTRODUCCIÓN ............................................................................................ 3
1.1. PROPÓSITO .................................................................................................. 4
1.2 ALCANCE........................................................................................................ 4
1.2. ÁMBITO DEL SISTEMA................................................................................... 5
1.3. DEFINICIONES, ACRÓNIMOS Y ABREVIATURAS ........................................... 5
1.4. REFERENCIAS............................................................................................... 6
1.5. VISIÓN GENERAL DEL DOCUMENTO ............................................................ 6
2. DESCRIPCIÓN GENERAL .............................................................................. 7
2.1. PERSPECTIVA DEL PRODUCTO.................................................................... 7
2.2. FUNCIONES DEL PRODUCTO ....................................................................... 8
2.3. CARACTERÍSTICAS DE LOS USUARIOS ........................................................ 8
2.4. RESTRICCIONES ......................................................................................... 12
2.5. SUPOSICIONES Y DEPENDENCIAS ............................................................. 13
2.6. REQUISITOS FUTUROS ............................................................................... 14
3. REQUISITOS ESPECÍFICOS ........................................................................ 15
3.1. INTERFACES EXTERNAS ............................................................................ 15
3.1.1. INTERFAZ DE USUARIO ...................................................................... 15
3.1.2. INTERFAZ DE HARDWARE ................................................................. 15
3.2. FUNCIONES................................................................................................. 16
3.3. REQUISITOS DE RENDIMIENTO .................................................................. 20
3.4. RESTRICCIONES DE DISEÑO ...................................................................... 20
3.5. ATRIBUTOS DEL SISTEMA .......................................................................... 20
3.6. REQUISITOS NO FUNCIONALES ................................................................. 21
2

1. INTRODUCCIÓN
Este documento presenta la especificación de requisitos para el diseño y
desarrollo de un aplicativo web de clasificación automática de correos
electrónicos en cuentas Microsoft, enfocado inicialmente en usuarios de la
Universidad de Cundinamarca, extensión Facatativá. El sistema busca facilitar la
organización del correo mediante el uso de técnicas de procesamiento de
lenguaje natural (PLN), vectorización con TF-IDF y clasificación utilizando un
modelo supervisado de regresión logística, todo esto sin almacenar información
sensible del usuario.
Hoy en día, el volumen de correos electrónicos que se recibe diariamente
puede resultar abrumador, lo que dificulta su adecuada organización y
priorización. Esta situación afecta tanto a estudiantes como a profesionales que
dependen del correo electrónico como canal principal de comunicación. Por eso,
contar con herramientas inteligentes que clasifiquen automáticamente los
mensajes puede representar una mejora significativa en la productividad y gestión
del tiempo. Este proyecto propone una solución accesible, escalable y segura que
aprovecha técnicas de inteligencia artificial para automatizar esa tarea de forma
eficiente.
El presente documento sigue el estándar IEEE 830 para la especificación
de requisitos del software. Este describe el propósito del sistema, sus funciones,
restricciones y otros aspectos clave para su implementación y desarrollo, con el fin
de asegurar que los objetivos propuestos se cumplan de manera clara y eficiente.
3

1.1. PROPÓSITO
El propósito de este documento es definir claramente los requisitos
funcionales y no funcionales para el desarrollo de un aplicativo web que
clasificará correos electrónicos de cuentas de Microsoft orientado a usuarios de
la Universidad de Cundinamarca Extensión Facatativá con alta demanda de
correos.
1.2 ALCANCE
El alcance del proyecto incluye el diseño, desarrollo e implementación de
un aplicativo web que permita vincular y gestionar múltiples cuentas de correos
Microsoft (mínimo 1 y hasta 3 cuentas por usuario, según configuración) para
clasificación de correos electrónicos por categorías para las personas con alta
demanda de correos electrónicos. Se utilizan técnicas de procesamiento de
lenguaje natural, TF-IDF y un modelo de clasificación supervisado basado en
regresión logística para analizar el contenido de los correos. El sistema prioriza la
seguridad (autorización delegada, sin capturar contraseñas) y no almacena
información sensible innecesaria. El proyecto también abarca pruebas con
usuarios finales y ajustes según los resultados obtenidos.
Este alcance cubre el ciclo completo de desarrollo, desde el de hardware
hasta la validación con la población objetivo.
4

1.2. ÁMBITO DEL SISTEMA
Este proyecto se centra en el desarrollo tecnológico aplicado a la
organización y clasificación automática de correos electrónicos en cuentas de
Microsoft. Está diseñado para ser utilizado por cualquier persona que necesite
mejorar la gestión de su bandeja de entrada, tanto en contextos personales como
laborales. El sistema puede ser accedido desde cualquier navegador moderno,
sin necesidad de instalaciones, y está pensado inicialmente para ser probado en
la Universidad de Cundinamarca, extensión Facatativá, con posibilidades de
ampliarse a más usuarios y entornos similares. Su diseño modular facilita la
ampliación a otros entornos y la integración futura con otros servicios de correo.
1.3. DEFINICIONES, ACRÓNIMOS Y ABREVIATURAS
Nombre Descripción
Interfaz de programación de aplicaciones que permite
Microsoft Graph
acceder de forma segura a buzones de Microsoft
API
(Outlook/Microsoft 365) para leer, consultar, mover o
clasificar correos mediante el sistema, según permisos
otorgados.
Programa o plataforma accesible desde un navegador de
Aplicativo web
internet, desarrollado para que los usuarios puedan gestionar
sus correos clasificados de forma sencilla desde cualquier
dispositivo con conexión.
Proceso mediante el cual los correos electrónicos son
Clasificación de
analizados automáticamente para asignarlos a diferentes
correos
categorías según su contenido.
electrónicos
Machine learning Área de la inteligencia artificial que se utiliza en este
proyecto para entrenar modelos capaces de identificar
patrones y clasificar los correos de manera eficiente.
Procesamiento de Tecnología que permite a los sistemas interpretar y analizar
lenguaje natural texto de manera similar a como lo haría un ser humano,
fundamental para entender el contenido de los correos.
Azure AD (Microsoft Servicio de identidad de Microsoft usado para autenticar
5

Entra ID) usuarios y gestionar permisos mediante OAuth 2.0.
OAuth 2.0 Protocolo de autorización que permite acceder a recursos del
usuario sin compartir contraseña, mediante tokens de acceso.
1.4. REFERENCIAS
Procesamiento de lenguaje natural. (s.f.). Instituto de Ingeniería del Conocimiento.
Recuperado de https://www.iic.uam.es/inteligencia/que-es-procesamiento-del-
lenguaje-natural/
Título del documento Referencia
Standard IEEE 830 -2008 IEEE
Procesamiento de lenguaje natural https://www.iic.uam.es/inteligencia/que-
¿Qué es? es-procesamiento-del-lenguaje-natural/
1.5. VISIÓN GENERAL DEL DOCUMENTO
Este documento de Especificación de Requisitos del Software (ERS) tiene
como propósito describir detalladamente los requisitos necesarios para el
desarrollo de un aplicativo web que clasifique correos electrónicos por categorías
y minimice el trabajo manual y la perdida de correos importantes. El documento
está estructurado de manera que cubra aspectos clave como el propósito del
sistema, sus funcionalidades principales, las interfaces y las restricciones que
deben ser consideradas durante su desarrollo.
6

2. DESCRIPCIÓN GENERAL
El objetivo principal del proyecto es diseñar y desarrollar un aplicativo web que
clasifique correos electrónicos de cuentas Microsoft por categorías, minimizando el
trabajo manual y la pérdida de correos importantes, inicialmente en la Universidad de
Cundinamarca, extensión Facatativá.
El sistema está basado en técnicas de procesamiento de lenguaje natural
(PLN), TF-IDF y un modelo supervisado basado en regresión logística para la
clasificación automática. El proyecto busca ser útil tanto para estudiantes como para
profesionales que reciben una gran cantidad de correos a diario, y se espera validar su
funcionalidad con usuarios reales para realizar mejoras continuas.
2.1. PERSPECTIVA DEL PRODUCTO
El aplicativo web de clasificación automática de correos se enfoca en ofrecer
una solución accesible para mejorar la gestión del correo electrónico en contextos de
alto volumen. Está pensado como una herramienta complementaria a la experiencia
de uso de Outlook/Microsoft, ayudando a los usuarios a identificar y organizar
rápidamente sus mensajes por categorías o carpetas desde una interfaz web clara.
Su diseño modular facilita la adaptación a distintos perfiles de usuario y la evolución
hacia nuevas funciones, como consultas asistidas por un chatbot simple.
7

2.2. FUNCIONES DEL PRODUCTO
El aplicativo para la clasificación de correos por categorías debe cumplir las
funciones que se presentan a continuación:
● Autenticar y vincular múltiples cuentas Microsoft (mínimo 1 por usuario)
usando OAuth 2.0 (Azure AD / Microsoft Entra ID), sin almacenar
contraseñas.
● Extraer correos desde Microsoft Graph API filtrando por fecha (fecha exacta y
rango), obteniendo metadatos: asunto, remitente, fecha, vista previa
(preview) y presencia de adjuntos.
● Clasificar automáticamente los correos en 6 categorías fijas del piloto:
Trabajo, Estudiante, Urgente, Salud, Spam, Otros, usando un modelo
de machine learning basado en TF-IDF como técnica de vectorización
y regresión logística como algoritmo de clasificación.
● Mostrar correos clasificados en una interfaz web tipo carpetas (SPA React):
lista, detalle y filtros (fecha, remitente, categoría, adjuntos).
● Incluir un chatbot simple por comandos que interprete consultas y llame
endpoints para responder (no IA compleja).
● Permitir al usuario cerrar sesión: El sistema ofrecerá la opción de cerrar sesión
y desconectar cuentas (revocar acceso). Esto refuerza el compromiso
del proyecto con la privacidad y la autonomía del usuario sobre su
información.
2.3. CARACTERÍSTICAS DE LOS USUARIOS
8

A continuación, se presentan las características de los usuarios del dispositivo:

| Tipo de usuario      | Administrador del sistema  |                    |               |
| -------------------- | -------------------------- | ------------------ | ------------- |
| Formación académica  | Profesional                |                    |               |
|                      | ●  Realizar                | la  configuración  | inicial  del  |

|     | sistema de clasificación de correos.  |     |     |
| --- | ------------------------------------- | --- | --- |

|     | ●  Instalar y mantener los programas y  |     |     |
| --- | --------------------------------------- | --- | --- |

algoritmos encargados de categorizar
Actividades
los correos.
●  Monitorear el correcto funcionamiento
|     | de  la plataforma  | y  resolver  | posibles  |
| --- | ------------------ | ------------ | --------- |
fallos técnicos.
|     | ●  Actualizar  | el software y ajustar  | los  |
| --- | -------------- | ---------------------- | ---- |
parámetros del sistema con base en
las pruebas realizadas.
  9

| Tipo de usuario  | Usuarios generales (personas que desean  |     |     |     |     |
| ---------------- | ---------------------------------------- | --- | --- | --- | --- |
organizar sus correos automáticamente)
| Formación académica  | No se requiere formación específica  |              |     |                   |     |
| -------------------- | ------------------------------------ | ------------ | --- | ----------------- | --- |
|                      | ●  Utilizar                          | el  sistema  |     | para  clasificar  |     |

|     | automáticamente  |     | sus  | correos  | en  |
| --- | ---------------- | --- | ---- | -------- | --- |

|     | diferentes categorías.  |     |     |     |     |
| --- | ----------------------- | --- | --- | --- | --- |

|     | ●  Recibir  | retroalimentación  |     | visual  | y/o  |
| --- | ----------- | ------------------ | --- | ------- | ---- |
Actividades
|     | auditiva  | inmediata  |     | sobre  | la  |
| --- | --------- | ---------- | --- | ------ | --- |
clasificación realizada.
●  Interactuar de manera directa con el
|     | sistema  | sin  | necesidad  |     | de  |
| --- | -------- | ---- | ---------- | --- | --- |
conocimientos técnicos avanzados.
|     | ●  Brindar   | retroalimentación  |       | sobre     | su  |
| --- | ------------ | ------------------ | ----- | --------- | --- |
|     | experiencia  | de                 | uso,  | ayudando  | a   |
validar la efectividad del sistema en la
gestión diaria de sus correos.

| Tipo de usuario  Desarrollador técnico  |     |     |     |     |     |
| --------------------------------------- | --- | --- | --- | --- | --- |
| Formación académica  Profesional        |     |     |     |     |     |
|                                         |     |     |     |     | 10  |

● Desarrollar y ajustar los algoritmos de
clasificación de correos electrónicos.
● Mejorar la precisión del sistema
mediante la realización de pruebas,
Actividades
evaluación de resultados y aplicación
de mejoras continuas.
● Personalizar el sistema de
clasificación para adaptarlo a las
necesidades y preferencias
específicas de los usuarios finales.
11

2.4. RESTRICCIONES
● Acceso limitado a Microsoft según los permisos otorgados:
El sistema solo podrá acceder a la información que el usuario autorice
explícitamente a través de los permisos administrados por Microsoft (Azure
AD/OAuth). No es posible leer o manipular correos fuera de los alcances
permitidos, lo cual limita el acceso únicamente a los datos necesarios para
realizar la clasificación y las acciones solicitadas por el usuario.
● Requiere conexión a Internet activa:
Para que el sistema funcione correctamente, es indispensable que el usuario
tenga una conexión a Internet activa. Tanto el proceso de autenticación como
la extracción y clasificación de correos dependen del acceso en tiempo real a
los servidores de Microsoft y a los recursos de la aplicación web.
● El sistema debe cumplir con las políticas de acceso a datos sensibles:
El proyecto debe ajustarse a las políticas de privacidad, seguridad y uso de
datos, lo que implica también pasar por los procesos de verificación que
exige para las aplicaciones que solicitan acceso a información sensible, como
los correos electrónicos. Esto impone ciertas restricciones sobre cómo se
maneja y presenta el acceso a los usuarios.
12

2.5. SUPOSICIONES Y DEPENDENCIAS
● Se asume que los usuarios podrán utilizar la plataforma web de forma intuitiva
y sin dificultades técnicas al momento de iniciar sesión, autorizar el acceso a
su cuenta de Microsoft y visualizar los correos clasificados.
● Se considera que los servidores de Microsoft (Microsoft Graph API / Microsoft
365) estarán disponibles y operativos para permitir la autenticación y extracción
de correos de manera continua.
● Se espera que los algoritmos de procesamiento de lenguaje natural (PLN), TF-
IDF y regresión logística alcancen un nivel aceptable de precisión para
clasificar los correos de manera adecuada según las categorías definidas.
● La información mostrada en la interfaz debe ser clara y comprensible para el
usuario final, permitiéndole identificar fácilmente la categoría asignada a cada
correo.
● La validación del sistema con usuarios reales será fundamental para detectar
posibles fallos, evaluar la precisión de la clasificación y realizar los ajustes
necesarios para mejorar el desempeño del proyecto.
13

2.6. REQUISITOS FUTUROS
● Mejora del modelo de clasificación: Se plantea actualizar los algoritmos de
clasificación incorporando modelos de aprendizaje profundo para mejorar la
precisión y adaptabilidad en la categorización de correos más complejos.
● Acciones sobre correos (mover/eliminar/marcar leído).
● Categorías personalizadas por usuario.
● Modelos avanzados (deep learning) y mejoras de representación de texto.
● Soporte para otros proveedores de correo (por ejemplo, Gmail).
● Optimización del procesamiento de texto: Se considera implementar
técnicas más avanzadas de procesamiento de lenguaje natural (PLN) para
entender mejor el contexto y contenido de los correos.
● Ampliación de categorías: Se propone ampliar el número de categorías
disponibles y de igual forma que los usuarios puedan personalizar sus
categorías.
● Funciones adicionales: Se podrían añadir nuevas funcionalidades como la
priorización automática de correos importantes o notificaciones inteligentes
para correos urgentes.
● Escalabilidad: A futuro, se buscará que el sistema sea fácilmente adaptable a
otros servicios de correo electrónico además de Microsoft (por ejemplo, Gmail),
y que pueda ser utilizado en diferentes contextos o por distintos tipos de
usuarios.
14

3. REQUISITOS ESPECÍFICOS
3.1. INTERFACES EXTERNAS
3.1.1. INTERFAZ DE USUARIO
● La página web contará con una sección de inicio de sesión donde el usuario
podrá autenticarse de forma sencilla y vincular sus cuentas de Microsoft
(Outlook/Microsoft 365) autorizando el acceso mediante OAuth 2.0.
● Una vez autorizado el acceso, el usuario verá una interfaz limpia y organizada
donde se mostrarán los correos clasificados por categorías de forma clara.
● Cada correo mostrará información resumida (asunto, remitente, fecha,
categoría asignada y si posee adjuntos) y permitirá acciones básicas como
mover a carpeta/categoría, marcar leído/no leído o eliminar (con confirmación).
● Se incluirá un campo de consulta tipo chatbot para búsquedas rápidas por
palabras clave, remitente, fechas o adjuntos, manteniendo la interacción simple
y guiada.
● Se dispondrán botones visibles para acciones como "Actualizar clasificación",
"Sincronizar correos" y "Cerrar sesión / Revocar acceso", asegurando una
navegación intuitiva.
3.1.2. INTERFAZ DE SOFTWARE
● El sistema estará alojado en un servidor o en la nube, eliminando la necesidad
de hardware físico específico en el lado del usuario.
15

● Los usuarios accederán al sistema desde cualquier dispositivo con conexión a
Internet, como un computador, tablet o celular, usando un navegador web
estándar.
● Se requiere que los dispositivos tengan compatibilidad básica con navegadores
modernos (Chrome, Edge, etc.) para garantizar el correcto funcionamiento de
la plataforma.
● La infraestructura del servidor deberá ser capaz de procesar las solicitudes de
autenticación, extracción y clasificación de correos de forma eficiente y segura.
3.2. FUNCIONES
Identificación del requerimiento RF01
Rol Usuario del aplicativo web
Nombre del requerimiento Autenticación o login
El sistema debe permitir iniciar sesión
Descripción del requerimiento
mediante OAuth 2.0 con Azure
AD/Microsoft Entra ID para acceder a
Microsoft Graph sin capturar
contraseñas.
O creando usuario y contraseña para
después ingresar con estos
Identificación del requerimiento RF02
Rol Usuario del aplicativo web
Nombre del requerimiento Acceso a los correos
Descripción del requerimiento El sistema debe permitir vincular y
gestionar mínimo 3 cuentas Microsoft
por usuario y almacenar tokens por
cuenta de forma segura.
Identificación del requerimiento RF03
Rol Usuario del aplicativo web
16

Nombre del requerimiento Sincronización/extracción de correos
vía Graph
Descripción del requerimiento El sistema debe consultar correos por
cuenta usando Microsoft Graph API
filtrando por fechas (fecha exacta y
rango), obteniendo metadatos y vista
previa.
17

Identificación del requerimiento  RF04
Rol  Usuario del aplicativo web
Indexación en base de datos
Nombre del requerimiento
| El  sistema  |     | debe  almacenar  |     | correos  |     |
| ------------ | --- | ---------------- | --- | -------- | --- |
Descripción del requerimiento
| indexados  | en      | PostgreSQL:  |     | remitente,  |     |
| ---------- | ------- | ------------ | --- | ----------- | --- |
| asunto,    | fecha,  | preview,     |     | indicador   | de  |
adjuntos y referencias (IDs de Graph).
Debe evitar duplicados por cuenta.

Identificación del requerimiento  RF05
Rol  Usuario del aplicativo web
Nombre del requerimiento  Clasificación automática por ML (TF-
IDF + Regresión logística)
| El  sistema  | debe  | clasificar  |     | los  correos  |     |
| ------------ | ----- | ----------- | --- | ------------- | --- |
Descripción del requerimiento
electrónicos en las categorías definidas
| (Trabajo,  | Educación,  |     | Salud,  | Spam,  |     |
| ---------- | ----------- | --- | ------- | ------ | --- |
Otros) utilizando un modelo supervisado
| implementado    |     | en         |     | scikit-learn,  |     |
| --------------- | --- | ---------- | --- | -------------- | --- |
| empleando       |     | TF-IDF     |     | para           | la  |
| representación  |     | vectorial  |     | del  texto     | y   |
Regresión Logística como algoritmo de
clasificación.

Identificación del requerimiento  RF06
Rol  Usuario del aplicativo web
Nombre del requerimiento  Visualización tipo carpetas en el Front
(React)
| El  sistema  |     | debe  mostrar  |     | “carpetas”  |     |
| ------------ | --- | -------------- | --- | ----------- | --- |
Descripción del requerimiento
virtuales por categoría y lista/detalle del
| correo,  | con  | filtros  | (fecha,  | remitente,  |     |
| -------- | ---- | -------- | -------- | ----------- | --- |
categoría, adjuntos).
  18

Identificación del requerimiento RF07
Rol Usuario del aplicativo web
Nombre del requerimiento Chatbot de comandos de consulta
(intents + entidades)
El chatbot debe interpretar comandos
Descripción del requerimiento
sencillos de consulta y llamar endpoints
para devolver resultados, sin usar IA
compleja
Identificación del requerimiento RF08
Rol Métricas de evaluación del modelo
Nombre del requerimiento Evaluación del modelo de clasificación
El sistema debe calcular y reportar
Descripción del requerimiento
matriz de confusion, y exactitud del
modelo usando un conjunto de
entrenamiento/prueba para evidencia
académica
Identificación del requerimiento RF09
Rol Usuario del aplicativo web
Nombre del requerimiento Logs básicos (sync y chatbot)
El sistema debe registrar eventos
Descripción del requerimiento
básicos: sincronizaciones (ok/error) y
comandos del chatbot simple para
trazabilidad.
Identificación del requerimiento RF10
Rol Usuario del aplicativo web
Nombre del requerimiento Cierre de sesión y revocación de
cuenta
El sistema debe permitir cerrar sesión y
Descripción del requerimiento
desconectar cuentas (revocar acceso a
nivel de aplicación), eliminando o
desactivando el cache de tokens.
19

3.3. REQUISITOS DE RENDIMIENTO
● El sistema debe ser capaz de autenticar al usuario, extraer los correos
autorizados y clasificarlos en categorías predeterminadas.
● La clasificación de correos se realizará de forma automática y eficiente, sin
necesidad de intervención manual del usuario.
● El aplicativo web requerirá una conexión a Internet activa para su correcto
funcionamiento, ya que se trabaja directamente con la Microsoft Graph API y
los modelos de clasificación alojados en el servidor.
● La interfaz de usuario debe mantenerse rápida y fluida, incluso en caso de un
gran volumen de correos extraídos, evitando bloqueos o tiempos de espera
prolongados.
3.4. RESTRICCIONES DE DISEÑO
● Se aplicarán principios de diseño centrados en el usuario, asegurando que
funciones esenciales como la autenticación, la visualización de correos
clasificados y el cierre de sesión sean fáciles de encontrar y utilizar.
● Se evitará el uso de elementos gráficos pesados o animaciones innecesarias
para no afectar el rendimiento ni distraer al usuario de la funcionalidad
principal.
3.5. ATRIBUTOS DEL SISTEMA
El aplicativo debe permitir que cualquier usuario, sin necesidad de
conocimientos técnicos avanzados, pueda autorizar el acceso a su cuenta de
20

Microsoft (Outlook/Microsoft 365) y visualizar la clasificación de sus correos de
manera clara. La página web estará diseñada para ser accesible desde diferentes
dispositivos (computadores, tabletas y móviles), asegurando que la navegación
sea fluida y sin complicaciones.
La precisión del modelo de clasificación es una prioridad, por lo que el
procesamiento de los correos mediante técnicas como PLN, TF-IDF y Regresión
logística debe garantizar resultados confiables. Además, el tiempo de respuesta
entre la autorización, el análisis de los correos y la visualización de las categorías
debe ser corto para ofrecer una experiencia ágil.
Pensando en la comodidad del usuario, el sistema será ligero en cuanto a
consumo de recursos, evitando recargar el navegador o requerir computadoras
de alto rendimiento para su uso.
3.6. REQUISITOS NO FUNCIONALES
● El sistema debe procesar los correos electrónicos y clasificarlos en un tiempo
objetivo no superior a un (1) minuto para un lote estándar de mensajes piloto.
● La plataforma se desarrollará con un frontend en React y un backend en
FastAPI (Python 3.11+), exponiendo servicios REST para autenticación,
sincronización, clasificación y consultas. Para persistencia se utilizará
PostgreSQL y, para facilitar un despliegue reproducible, se recomienda el uso
de Docker (por ejemplo, docker-compose para la base de datos).
● Deberá ser capaz de integrarse con futuras actualizaciones de software,
21

permitiendo añadir nuevas categorías o mejorar los algoritmos de clasificación
sin necesidad de una reestructuración significativa.
● El código y la arquitectura del sistema deben ser claros y modulares para
facilitar futuras modificaciones, mantenimiento y mejoras.
● El sistema debe funcionar de manera estable bajo diferentes volúmenes de
correos, desde bandejas de entrada pequeñas hasta aquellas con miles de
mensajes.
Nota: Los requerimientos anteriores podrán ser modificados o ampliados de acuerdo
con la dinámica del proceso de desarrollo, para cumplir de manera adecuada con los
objetivos planteados. Cualquier cambio en los requerimientos será realizado en
función de los resultados obtenidos y retroalimentación.
22