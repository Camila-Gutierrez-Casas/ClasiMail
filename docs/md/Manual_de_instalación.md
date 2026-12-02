MANUAL DE INSTALACIÓN

APLICATIVO WEB DE
CLASIFICACIÓN POR

CATEGORÍAS DE CORREOS
ELECTRÓNICOS

MEDIANTE TÉCNICAS DE
MACHINE LEARNING EN

LA UNIVERSIDAD DE
CUNDINAMARCA, EXTENSIÓN
FACATATIVÁ.

MANUAL DE INSTALACIÓN

CONTENIDO
I.

Introducción  ...................................................................................................... 4

1.

Requisitos del sistema ................................................................................. 4

1.1 Requisitos de Hardware…………………………………………………….4

1.2 Requisitos de Software……………………………………………………...4

I.

II.

III.

IV.

V.

VI.

Instalacion de visual studio code…………………………………………..……5

Instalacion de Python………………………………………………………...…..5

Instilacion de git………………………………………………………….………..6

Instalacion de node.js…………………………………………………………….6

Instalacion de psstgressql Docker………………………………………………6

Instalacion de microsoft c++ build tool………………………………………….7

VII.  Configuracion de microsoft azure y microsoft api……………………….…….7

2.

Clonacion del proyecto ................................................................................... 8

2.1 Instalación de apache………………………………………………………………..8

2.2 Configuración del backend (fastapi)…………………………………..……………9

2.3 Instalación dependencias……………………………………………….…………..10

2.4 Configuracion de variables de entorno…………………………………………….11

2.5 Configuracion de la seguridad………………………………………………………12

2.6 Integración con Microsoft Graph API………………………………………………12

2.7 Ejecución del servidor backend…………………………………………….……….12

Tabla de ilustraciones
Ilustración 1. Clonar el repositorio con el programa en el computador .................... 8
Ilustración 2. Instalación de Apache ......................................................................... 9
Ilustración 3. Creación del entorno virtual mediante un comando en PowerShell. .. 9
Ilustración 4. Activacion del venv ............................................................................. 10
Ilustración 5. Instalación de los requerimientos. ...................................................... 8
Ilustración 6.   Creacion del env en el programa donde se crea y guarda la información
importante  .............................................................................................................. 10
Ilustración 7. Ejecucion del programa mediante comando .................................... 10

Ilustración 8. Creacion del env en el programa donde se crea y guarda la información
importante ............................................................................................................. 11
Ilustración 9. Ejecucion del programa mediante comando .................................... 12

INTRODUCCIÓN

Este  manual  describe  el  proceso  de  instalación,  configuración  y  ejecución  del

Aplicativo  web  de  clasificación  por  categorías  de  correos  electrónicos  mediante

técnicas  de  machine  learning  en  la  Universidad  Cundinamarca,  Extensión

Facatativá,  el  cual  permite  conectar  cuentas  de  Microsoft  Outlook,  sincronizar

correos  y  clasificarlos  automáticamente  mediante  un  modelo  de  inteligencia

artificial.

El sistema está compuesto por:

•  Frontend (React)

•  Backend (FastAPI)

•  Base de datos (PostgreSQL)

•

Integración con Microsoft Graph API

•  Modelo de clasificación (TF-IDF + Regresión Logística)

1.  REQUISITOS DEL SISTEMA

Se recomienda desplegar la aplicación en un servidor con sistema operativo Ubuntu

donde se necesitará configurar el sistema de la siguiente manera:

1.1.  Requisitos de Hardware

▪  Procesador: Intel i3 o superior

▪  RAM: mínimo 4 GB (recomendado 8 GB)

▪  Espacio en disco: mínimo 2 GB

1.2.  Requisitos de Software

▪

Instalar previamente:

▪  Python 3.10 o superior

▪  Node.js (versión 18 o superior)

▪  PostgreSQL

▪  Git

▪  Docker (opcional pero recomendado)

▪  Navegador web (Chrome, Edge, Firefox)

I.

INSTALACION DE VISUAL STUDIO CODE

Donde  se  desarrollo  el  programa  fue  en  el  editor  de  código  Visual  Studio

Code, recomendado.

En el siguiente url puedes descargar el editor de código Visual Studio Code

https://code.visualstudio.com/download,

para

diferentes

sistemas

operativos.

Facilita  la  edición  de  archivos,  apertura  de  terminales,  instalación  de

extensiones para Windows y seguir los pasoso del asistente de instalación.

Una vez instalado, se recomienda agregar las siguientes extensiones:

❖  Python

❖  Pylance

❖  JavaScript and TypeScript

❖  Docker

❖  PostgreSQL

II.

INSTALACION DE PYTHON

Python  es  el  lenguaje  base  utilizado  para  el  backend  del  sistema.  El

backend fue desarrollado con FastAPI, por lo cual es indispensable contar

con Python instalado para poder ejecutar el servidor, instalar dependencias

y correr la API.

Se recomienda instalar Python 3.10 o superior.

En la siguiente url lo puedes encontrar https://www.python.org/downloads/

Para  verificar  que  se  descarog  el  Python  y  además  la  versión  pon  el

siguiente comando en una terminal,

[python –versión

[pip –version

]

]

III.

INSTILACION DE GIT

Git  permite  clonar  el  repositorio  del  proyecto  desde  Git  y  administrar  el

código  fuente.  Con  el  siguiente  url  puedes  ingresar  para  descargar  el  git

https://git-scm.com/install/

Para verificar que esta descargado y que versión en una terminal ejecuta el

siguiente código

[git –version

]

Luego,  el  proyecto  se  clona  desde  el  repositorio  oficial  en  una  carpeta

donde el usuario tenga permisos, como Documentos o Escritorio.

[cd C:\Users\TU_USUARIO\DONDE QUIERES GUARDAR EL REPO      ]

[git    clone    https://github.com/CamilaGutierrezCasas-ing/Proyecto_Grado-

ClasificadorDeCorreosElectronicosA-aniendoChatbot.git]

No  se  recomienda  clonar  el  proyecto  dentro  de  C:\Windows\System32,  ya

que  es  una  carpeta  protegida  por  el  sistema  operativo  y  puede  generar

errores de permisos.

IV.

INSTALACION DE NODE.JS

Node.js es necesario para ejecutar el frontend del sistema, desarrollado con

React. React permite construir la interfaz gráfica con la que interactúan los

usuarios, administradores y secretarias.

Se recomienda instalar Node.js versión 18 o superior.

V.

INSTALACION DE PSSTGRESSQL DOCKER

El  sistema  necesita  una  base  de  datos  para  almacenar  usuarios,  roles,

cuentas  Microsoft  conectadas,  correos  sincronizados,  categorías  y

clasificaciones.  Docker  permite  ejecutar  la  base  de  datos  dentro  de  un

contenedor, evitando configuraciones manuales complejas.

VI.

INSTALACION DE MICROSOFT C++ BUILD TOOL

Algunas  librerías  de  Python  pueden  requerir  herramientas  de  compilación

en  Windows.  Por  esta  razón,  si  durante  la  instalación  de  dependencias

aparece  un  error  relacionado  con  compilación,  se  recomienda  instalar

Microsoft C++ Build Tools.

Esta  herramienta  permite  compilar  paquetes  necesarios  para  Python

cuando no se instalan automáticamente.

VII.  CONFIGURACION DE MICROSOFT AZURE Y MICROSOFT API

El sistema se integra con Microsoft Outlook mediante Microsoft Graph API.

Esta  integración  permite  que  el  usuario  conecte  su  cuenta  Microsoft,

autorice el acceso y sincronice correos electrónicos dentro del aplicativo.

Para esto, se debe registrar una aplicación en el portal de Azure.

Pasos generales:

❖  Ingresar a Microsoft Azure Portal.

❖  Ir a Microsoft Entra ID.

❖  Seleccionar App registrations.

❖  Crear un nuevo registro de aplicación.

❖  Copiar el Application Client ID.

❖  Crear un Client Secret.

❖  Configurar

la

URL

de

redirección:

http://localhost:8000/api/v1/microsoft/callback

❖  Agregar  permisos  de  Microsoft  Graph,

como:  Mail.Read

User.Read offline_access

2.  CLONACION DEL PROYECTO

Antes de iniciar con la instalación del programa toca clonar el repositorio con que está en

github, para esto abrimos el powershell y en la terminal ponemos lo siguiente:

Primero vamos a una carpeta donde el usuario tenga permisos de escritura, como
Documentos o Escritorio, ya que intentar clonar en directorios del sistema como
C:\Windows\System32 generará errores de permisos en este caso vamos a
documentos del usuario del computador, posterior clonamos el repositorio con el
siguiente comando

Ilustración 1. Clonar el repositorio con el programa en el computador

2.1.

INSTALACIÓN DE APACHE

El primer programa por instalar es Apache, para desplegar la aplicación a partir de

este servidor que procesa peticiones y sirve contenido web vía HTTP.

Para esto, desde la consola ejecutamos el comando

sudo apt-get install apache2

e introducir la tecla ‘Y’, y seguido pulsar Enter

Ilustración 4. Instalación de Apache

2.2.

CONFIGURACIÓN DEL BACKEND (FASTAPI)

El  backend  del  sistema  está  desarrollado  utilizando  FastAPI,  un  framework

moderno  de  Python  diseñado  para  la  construcción  de  APIs  rápidas,  eficientes  y

seguras.  Este  componente  es  el  encargado  de  gestionar  la  lógica  del  sistema,

incluyendo  la  autenticación  de  usuarios,  la  conexión  con  la  base  de  datos,  la

integración con Microsoft Graph API y la ejecución del modelo de clasificación de

correos electrónicos.

Python es el lenguaje base de desarrollo del backend, por lo cual es indispensable

contar con una versión compatible instalada en el sistema.

Vamos  a  crear  el  entorno  virtual,  para  garantizar  un  entorno  de  trabajo  asilado  y
evitar conflictos entre dependencias, se recomienda crear un entorno virtual.

Para crear el entorno virtual se ejecuta el siguiente comando:

Ilustración

5.

Creación

del

entorno

virtual

mediante

un

comando

en

PowerShell.

Para que se active el venv se ejecuta lo siguiente venv\Scripts\activate, veras un

icono verde al inicio de la línea que diga (venv)

Ilustración 6. Activacion del venv

La activación del entorno permitirá trabajar exclusivamente con las dependencias del

proyecto

2.3.

INSTALACIÓN DEPENDENCIAS

El sistema requiere un conjunto de librerías específicas para su correcto

funcionamiento, tales como FastAPI, SQLAlchemy, Pydantic, entre otras. Estas se

encuentran definidas en el archivo requirements.txt.

Para instalar todas las dependencias necesarias se ejecuta el siguiente comando:

Primero nos vamos a cd backend_base donde están los requerimientos del backend,
posterior instalamos lo que se encuentra en requirements con el siguiente comando.

Ilustración 7. Instalación de  los requerimientos.

Este proceso descargará e instalará automáticamente todas las librerías

requeridas para la ejecución del backend.

2.4.  CONFIGURACION DE VARIABLES DE ENTORNO

El sistema utiliza un archivo de configuración .env para almacenar variables
sensibles y parámetros de conexión, como credenciales de base de datos, claves de
seguridad y configuración de integración con servicios externos.

Se debe crear un archivo .env en la raíz del proyecto con la siguiente estructura:

Siendo así que en .env que esta por defecto en el repositorio de github tiene esta
configuración.

Ilustración 8. Creacion del env en el programa donde se crea y guarda la información importante

2.5.  CONFIGURACION DE LA SEGURIDAD

El backend implementa mecanismos de seguridad basados en autenticación mediante tokens
JWT (JSON Web Tokens). Estos tokens permiten validar la identidad del usuario y controlar el
acceso a los diferentes recursos del sistema.

El algoritmo utilizado para la generación de tokens es HS256, el cual garantiza la integridad
de la información mediante firmas digitales. Esta configuración se define dentro de las
variables de entorno y es utilizada automáticamente por el sistema durante el proceso de
autenticación.

2.6.

Integración con Microsoft Graph API

El sistema se conecta con cuentas de correo electrónico de Microsoft Outlook mediante la API
de Microsoft Graph. Esta integración permite acceder a los correos electrónicos del usuario,
sincronizarlos y enviarlos al modelo de clasificación.

Para esto, es necesario registrar una aplicación en el portal de Azure y obtener las
credenciales correspondientes (Client ID y Client Secret), las cuales deben ser configuradas
en el archivo .env.

2.7.  Ejecución del servidor backend

Una vez  configurado el entorno y las dependencias, se pone a ejecutar el servidor backend
mediante el siguiente comando

Ilustración 9. Ejecucion del programa mediante comando

Este comando inicia el servido en modo desarrollo, permitiendo realizar cambios en el código
sin necesidad de reiniciar manualmente.

El backend estará disponible en la siguiente dirección: http://localhost:8000

