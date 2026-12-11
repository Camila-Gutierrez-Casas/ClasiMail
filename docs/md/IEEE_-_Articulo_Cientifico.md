1

Aplicativo Web de Clasificación por
Categorías de Correos Electronicos Mediante
Técnicas de Machine Learning en la
Universidad de Cundinamarca, Extensión
Facatativá

Camila Gutierrez Casas1, Janine Valentina Casas Mahecha2

Facultada de Ingeniería de Sistemas y Computación, Universidad de Cundinamarca, Facatativá, Cundinamarca

1camilagutierrezc@ucundinamarca.edu.co,  2janinevcasas@ucundinamarca.edu.co

Resumen  -  Actualmente,  el  correo  electrónico  se  ha
convertido  en  el  principal  modo  de  comunicación  en
ambientes académicos y laborales, lo que ha llevado a un
aumento  notable  en  la  cantidad  de  información  que  las
personas deben manejar a diario, esta realidad complica la
organización  y  la  consulta  eficiente  de  los  mensajes,
particularmente cuando se reciben grandes cantidades de
correos con diferentes fines, ante esta situación, se plantea
la  necesidad  de  crear  herramientas  tecnológicas  que
ayuden a mejorar la gestión del correo electrónico a través
de la automatización de su categorización. En este marco,
el presente proyecto tiene como objetivo el desarrollo de
una aplicación web que permita la clasificación automática
electrónicos,  utilizando  métodos  de
de
correos
procesamiento  de
lenguaje  natural  y  técnicas  de
aprendizaje automático. El sistema incorpora un modelo
que utiliza el método TF-IDF para representar el texto y
regresión logística para clasificar los correos en distintas
categorías como salud, trabajo, educación, spam y otras,
además,  la  aplicación se integra con servicios de correo
electrónico mediante autenticación segura (OAuth 2. 0), lo
que facilita el acceso a correos reales sin poner en riesgo
las credenciales del usuario, asimismo, se añade un chatbot
básico que mejora la interacción del usuario con el sistema,
permitiendo realizar búsquedas específicas de correos por
fecha o por palabras clave. Para llevar a cabo el desarrollo
del proyecto se adoptó una metodología ágil fundamentada
en Scrum y Kanban, lo que posibilitó una construcción del
sistema  de  manera  iterativa  e  incremental,  también  se
establecieron requisitos funcionales y técnicos, se diseñó la
arquitectura del sistema, y se llevaron a cabo pruebas para
validar  el  correcto  funcionamiento  del  modelo  de
clasificación.  Como  resultado,  se  logró  un  sistema
operativo  que  organiza  automáticamente  los  correos
electrónicos,  mejorando  la  eficacia  en  su  gestión  y
facilitando el acceso a la información pertinente para el
usuario.

Abstract  -  Currently,  email  has  become  the  primary
mode  of  communication  in  academic  and  professional
environments,  leading  to  a  significant  increase  in  the
amount  of  information  people  must  manage  daily.  This

reality complicates the organization and efficient retrieval of
messages,  particularly  when  receiving  large  volumes  of
emails  with  varying  content.  Given this situation, the need
arises to create technological tools that help improve email
management  through the automation of its categorization.
Within this framework, the present project aims to develop a
web application that enables the automatic classification of
emails  using  natural  language  processing  methods  and
machine  learning  techniques.  The  system  incorporates  a
model  that  uses  the  TF-IDF  method  to  represent  text  and
logistic regression to classify emails into different categories
such  as  health,  work,  education,  spam,  and  others.
Furthermore, the application integrates with email services
using secure authentication (OAuth 2.0), facilitating access to
real emails without compromising user credentials. A basic
chatbot is also included to enhance user interaction with the
system,  allowing  for  specific  email  searches  by  date  or
keywords.  An  agile  methodology  based  on  Scrum  and
Kanban was adopted for the project's development, enabling
iterative  and  incremental  system  construction.  Functional
and  technical  requirements  were  configured,  the  system
architecture  was  designed,  and  tests  were  conducted  to
validate the classification model's functionality. As a result,
an  operating  system  was  achieved  that  automatically
organizes  emails,  improving  management  efficiency  and
facilitating access to relevant information for the user

I.  INTRODUCCIÓN
El aumento en la utilización del correo electrónico como el
principal medio de comunicación en los ámbitos educativos y
laborales ha provocado un crecimiento notable en la cantidad
de información que los usuarios deben manejar a diario, esta
circunstancia  complica  la  organización  efectiva  de  los
mensajes, especialmente al gestionar grandes cantidades de
correos  con  distintos  fines,  como  información  académica,
laboral, personal o publicidad no solicitada.
En este marco, se presenta la necesidad de crear herramientas
tecnológicas  que  mejoren  la  administración  del  correo
electrónico  mediante  la  automatización  de  procesos  de
categorización,  por  consiguiente,  en  la  Universidad  de
Cundinamarca,  sede  Facatativá,  se  propone  desarrollar un
aplicativo  web  que  sea  capaz  de  clasificar  los  correos
electrónicos automáticamente en varias categorías, empleando
automático.
técnicas

aprendizaje

PLN

de

y

El  sistema  se  ha  diseñado  para  integrarse  con
plataformas de correo como Outlook, permitiendo a los
usuarios  acceder  a  sus  mensajes  y  organizarlos
automáticamente  en  función  de  su  contenido,  para
alcanzar este objetivo, la aplicación utiliza un modelo
basado en TF-IDF y regresión logística, lo que posibilita
el análisis del texto de los correos y la asignación de una
categoría específica.

Además, el sistema incluye un chatbot básico que mejora
la interacción del usuario, permitiendo hacer consultas
como buscar correos por fecha o por palabras clave.

El aplicativo se compone de los siguientes módulos:

-  Módulo  de  autenticación: permite al usuario
acceder al sistema mediante un proceso seguro
utilizando  OAuth  2.0  con  Microsoft  entra,
garantizando  que  las  credenciales  no  sean
almacenadas directamente en la aplicación.

-  Módulo de procesamiento y clasificación: se
encarga de analizar el contenido de los correos
de
electrónicos
técnicas
procesamiento  de
lenguaje  natural  y
clasificarlos  automáticamente  en  categorías
como salud, trabajo, educación, spam u otros.

mediante

-  Módulo de interfaz de usuario: desarrollado en
React,  permite  visualizar
los  correos
organizados  en  carpetas  de  manera  clara  e
intuitiva.

-  Módulo  de  chatbot:  permite  al  usuario
interactuar con el sistema mediante consultas
básicas
los  correos
electrónicos.

relacionadas

con

II.  OBJETIVOS

A.  Objetivo General

Desarrollar un aplicativo web para la clasificación

automática de correos electrónicos que optimice la
organización mediante técnicas de aprendizaje automático
y procesamiento de lenguaje natural.

B.  Objetivos Específicos
1.  Realizar  la  revisión  del  estado  del  arte  y  el
levantamiento de requerimientos del sistema para la
clasificación de correos electrónicos.

2.  Diseñar  el  aplicativo  de  clasificación  automática
utilizando  técnicas  de  procesamiento  de  lenguaje
natural y un modelo de regresión logística, integrado a
una aplicación web conectada a Outlook.

3.  Evaluar  el  funcionamiento  del  sistema  mediante
pruebas  que  permitan  verificar  su  desempeño  en la
clasificación de correos electrónicos

2

III.  METODOLOGÍA

El  desarrollo  del  proyecto  se  realiza  mediante  una

metodología ágil

basada en Scrum ligero complementado con Kanban. Scrum
permite organizar el trabajo en iteraciones cortas denominadas
sprints, en las cuales se desarrollan y entregan funcionalidades
del sistema de manera incremental.

Por su parte, Kanban permite visualizar el flujo de trabajo

mediante tableros

que  organizan  las  tareas  en  diferentes  estados,  como
pendiente,  en  desarrollo  y  finalizado,  facilitando  el
seguimiento del progreso del proyecto.

Esta  combinación  permite  organizar  el  desarrollo  del

software de manera

iterativa e incremental, facilitando la adaptación a cambios

durante el desarrollo del sistema.

El proyecto se organizará en cuatro fases, cada una alineada

a los objetivos

específicos planteados.

Fase 1: Análisis de requerimientos
Fase 2: Diseño del sistema
Fase 3: Pruebas del sistema
Fase 4: Documentación de resultados

Para evaluar el desempeño del modelo de clasificación se

emplea una

metodología cuantitativa, basada en el análisis estadístico de
los resultados obtenidos durante las pruebas del sistema. El
modelo  es  evaluado  utilizando  métricas  comunes  en
problemas de clasificación de texto, tales como F1-score, la
cual permite medir la capacidad del sistema para clasificar
correctamente los correos electrónicos.

IV.  RESULTADOS

El diseño del sistema web para la categorización automática

de correos electrónicos

permitió comprobar, en un ambiente práctico y efectivo, la
aplicación de técnicas de procesamiento de lenguaje natural y
aprendizaje  automático  como  una  opción  válida  para  la
estructuración  y  administración  de  grandes  cantidades  de
información digital, la puesta en marcha del sistema evidenció
que tareas que tradicionalmente se efectúan de forma manual,
como  la  revisión,  clasificación  y  localización  de  correos,
pueden  ser  mucho  más  eficientes  al  utilizar  modelos  de
clasificación supervisada y herramientas de automatización.

Durante  las  diferentes  etapas  del  proyecto  se  lograron

resultados en los ámbitos

4.  Documentar los resultados obtenidos del sistema en el

artículo de investigación

investigativo y tecnológico, mostrando un cumplimiento
progresivo de los objetivos establecidos desde la fase inicial

de análisis hasta la validación final del sistema, en la etapa
de  investigación,  se  logró  crear  un  estado  del  arte
actualizado  que  permitió  identificar  las  técnicas  más
comunes  en  la  clasificación de correos electrónicos, así
como elegir la regresión logística y la representación TF-
IDF como la combinación más adecuada para desarrollar el
modelo,  teniendo  en  cuenta  su  eficacia,  capacidad  de
interpretación  y  buen  rendimiento  en  las  tareas  de
clasificación de textos.

Desde el aspecto de desarrollo de software, se construyó
una arquitectura operativa compuesta por un frontend en
React,  un  backend  en  Python  con  FastAPI,  una  base  de
datos en PostgreSQL y la integración con los servicios de
Microsoft Outlook mediante autenticación segura utilizando
OAuth 2.0 y Microsoft, esta estructura no solo habilitó la
sincronización  de  correos  reales  desde  cuentas  tanto
institucionales como personales, sino que también permitió
su  procesamiento  automático  dentro  de  la  plataforma,
garantizando  una  experiencia  de  uso  más  ordenada  y
eficiente.

Los  resultados  alcanzados  no  solamente  indican  el
desempeño del modelo de clasificación implementado, sino
que  también  demuestran  la  integración  efectiva  de  los
diversos elementos del sistema, incluyendo la visualización
de  correos  organizados por categorías, la posibilidad de
corregir  manualmente  las  etiquetas,  el  seguimiento  de
métricas por parte del administrador y la inclusión de un
chatbot sencillo basado en reglas para facilitar consultas
rápidas sobre los mensajes guardados, esta última función
adicional mejoró la usabilidad del sistema, posibilitando
consultas más dinámicas referentes a fechas, palabras clave
o categorías específicas.

De igual forma, la aplicación de la metodología Scrum
ligera junto con Kanban posibilitó un seguimiento continuo
del progreso del proyecto, facilitando la organización de
tareas,  la  asignación  de  responsabilidades  entre  los
miembros del equipo y la documentación continua de cada
fase.

En conjunto, los resultados demuestran que el sistema
creado va más allá de ser solo una propuesta teórica, ya que
se presenta como una solución concreta y operativa que
responde  a  una  necesidad  real  en  el  manejo  de  correos
institucionales  como  personales,
electrónicos
aportando  eficiencia,  orden  y  soporte  en  la  toma  de
decisiones respecto a la información recibida a diario.

tanto

A.  Resultados por objetivo
En relación con el primer objetivo específico, se llevó a
cabo  un  análisis  del  estado  actual  que  facilitó  la
identificación de las técnicas predominantes empleadas en
la clasificación automática de correos electrónicos, entre
estas se destacan Naïve Bayes, Máquinas de Vectores de
Soporte  (SVM),  regresión  logística,  redes  neuronales
avanzadas, así como modelos más recientes fundamentados
en transformadores como BERT y GPT, los cuales se han
utilizado en tareas de clasificación y detección de spam o
fraudes, este examen ayudó a entender cómo ha progresado
el aprendizaje automático en la gestión eficiente del correo
electrónico, además de reconocer las ventajas y desventajas

3

de cada método según el entorno en el que se aplique.

Con  base  en  este  estudio,  se  concluyó  que  optar  por
modelos supervisados, junto con métodos de vectorización
como TF-IDF, constituye una opción efectiva, práctica y fácil
de implementar para crear soluciones operativas en contextos
académicos y prácticos, la elección de la regresión logística
como el modelo principal se basó en criterios de precisión,
facilidad de interpretación, menor carga computacional y la
sencilla integración con el backend del sistema, lo cual resultó
ser adecuado para los objetivos del proyecto y el manejo de las
categorías  establecidas,  que
trabajo,
educación, spam, urgente y otros.

incluyen  salud,

Asimismo,  se

levantamiento  de
llevó  a  cabo  el
requerimientos  del  sistema,  identificando  los  principales
actores dentro de la plataforma, estos se definen como usuario,
secretaria  y  administrador,  cada  uno  desempeñando  roles
específicos en el funcionamiento del aplicativo, el usuario
final interactúa directamente con los correos sincronizados
desde  Outlook,
reportes  y  el
comportamiento  general  del  sistema,  mientras  que  el
administrador supervisa el desempeño del modelo, analiza
métricas  generales  y  ejecuta  procesos  de  reentrenamiento
cuando es necesario.

la  secretaria

revisa

A partir de esta identificación se establecieron funciones
esenciales como el registro e inicio de sesión, autenticación
mediante OAuth 2. 0 con Microsoft, vinculación de cuentas de
Microsoft, sincronización automática de correos, clasificación
en categorías, filtrado por cuenta o categoría, visualización
detallada de los mensajes, corrección manual de etiquetas y
consulta a través de un chatbot sencillo basado en reglas, estas
funcionalidades  fueron  organizadas  mediante  diagramas
UML,  casos  de  uso  y especificaciones funcionales, lo que
permitió  estructurar  técnicamente  el  sistema  antes  de  su
implementación.

Este proceso proporcionó una base sólida para el diseño del
sistema, asegurando que se tuvieran en cuenta las necesidades
reales de los usuarios desde el inicio del desarrollo, evitando
así inconsistencias en etapas posteriores, también facilitó la
planificación  del  proyecto  dentro de una metodología ágil
como Scrum ligero y Kanban, permitiendo una distribución
organizada de las tareas y manteniendo la trazabilidad entre
los requerimientos.

Fig.  1. Diagrama de casos de uso general

Para el segundo objetivo, se logró crear e implementar una
aplicación  web  que  sigue  un  modelo  cliente-servidor,
combinando  diferentes  tecnologías  que  favorecieron  el
desarrollo de una solución completa, funcional y que responde
a la necesidad real de organizar automáticamente el correo
electrónico, esta estructura facilitó la división de tareas entre la
interfaz del usuario, la lógica del negocio, el procesamiento
del modelo de clasificación y la gestión segura de los datos,
asegurando  un  sistema  más  escalable,  mantenimiento
simplificado y mayor eficiencia.

El frontend fue creado utilizando React, lo que ofreció una
interfaz  clara,  fácil  de  usar  y  que permite una navegación
sencilla para visualizar y administrar los correos electrónicos
clasificados,  desde  este  nivel,  el  usuario  puede  realizar
acciones  como  ver  mensajes  organizados  por  categorías,
consultar detalles de cada correo, filtrar por cuenta o categoría,
corregir  clasificaciones  erróneas  manualmente  y  hacer
consultas rápidas a través del chatbot integrado, el diseño de la
interfaz se centró en proporcionar una experiencia simple y
efectiva,  priorizando  la  facilidad  de uso y la organización
visual de la información.

En  cuanto  al backend, este fue programado en Python con
FastAPI, una herramienta que facilitó la creación de una API
sólida y eficiente para manejar la lógica principal del sistema,
desde aquí se gestionan procesos como la autenticación de
usuarios,  la  sincronización  de  correos  desde  Outlook,  la
conexión con la base de datos PostgreSQL, la comunicación
con el modelo de clasificación y el seguimiento de métricas
para monitorizar el sistema. FastAPI fue una elección acertada
debido  a  su  rapidez,  compatibilidad  con  modelos  de
aprendizaje automático y su fácil integración con servicios
externos.

También  se  elaboró  el  modelo  de  aprendizaje  automático
empleando  la  técnica  TF-IDF  para  representar  el  texto  de
forma  vectorial  y  regresión  logística  como  el  algoritmo
principal  de  clasificación  supervisada,  esta  combinación
permitió convertir el contenido textual de los correos en datos
que  el  modelo  puede  procesar,  identificando  patrones
lingüísticos importantes para clasificar automáticamente en
categorías como salud, trabajo, educación, spam, urgente y
otros, la decisión de utilizar regresión logística se fundamentó
en su destacado rendimiento en tareas de clasificación textual,
su bajo costo computacional y su sencillez de interpretación
comparado con modelos más complejos.

Además,  el  sistema  ofrece  la  opción  de  realizar  ajustes
manuales en las categorías asignadas, lo que no solo mejora la
experiencia del usuario, sino que también permite enriquecer
futuros  procesos  de  recalibración  del  modelo,  esta
característica agrega valor al sistema al hacerlo más versátil y
capaz de mejorar continuamente su rendimiento basado en el
uso real de la plataforma.

La integración con Microsoft Outlook a través de OAuth 2. 0 y
Microsoft hizo posible trabajar con correos auténticos en lugar
de datos ficticios, este mecanismo de autenticación asegura
que las credenciales del usuario no se guarden directamente en
la aplicación, ya que Microsoft proporciona tokens temporales
con permisos específicos, lo que refuerza la seguridad y la
protección de la información personal.

4

Además, se implementó un chatbot básico que utiliza reglas y
procesamiento  elemental  del  lenguaje  natural,  creado  para
atender preguntas sobre los correos almacenados, tales como
búsquedas por fechas, palabras clave o categorías específicas,
aunque su operación es bastante simple, esta herramienta mejora
la forma en que se interactúa con el sistema y añade un nivel
extra de asistencia para la gestión rápida de la información.

Fig.  2. Interfaz de autenticación

En  relación  con  el  tercer  objetivo,  se  llevaron  a  cabo
pruebas tanto a nivel individual como colectivo para medir el
rendimiento  global  del  sistema  y  asegurar  que  todos  sus
elementos operaban adecuadamente, tanto de forma aislada
como  en  conjunto,  estas  evaluaciones  hicieron  posible
comprobar no solo la efectividad del modelo de clasificación,
sino  también  la  consistencia  de  la  arquitectura  creada,  la
correcta  sincronización  de  los  correos  electrónicos  y  la
adecuada interacción entre el frontend, backend, base de datos
y servicios externos.

A nivel individual, se evaluaron funciones específicas como
el proceso de autenticación usando OAuth 2. 0 con Microsoft
Outlook,  la  sincronización  automática  de  correos,  la
visualización  de  mensajes  en  la  interfaz,  el  filtrado  por
categorías, la consulta vía chatbot y la corrección manual de
etiquetas que el sistema asignó, cada una de estas funciones se
verificó para garantizar que respondiera apropiadamente a las
acciones del usuario y que el flujo de información dentro de la
plataforma se mantuviera consistente.

El modelo de clasificación se examinó a través de métricas
como  la  exactitud,  el  análisis  de  la  matriz  de  confusión,
herramientas que ayudaron a entender el comportamiento del
algoritmo  frente  a  las  distintas  categorías  de  correos
electrónicos  planteadas  en  el  proyecto,  estas  métricas
facilitaron la evaluación del rendimiento real del modelo y
ayudaron a visualizar cómo se distribuían los aciertos y errores
en la clasificación automática.

Los  resultados  muestran  que  el  modelo  es  capaz  de
clasificar correctamente una parte considerable de los correos
electrónicos, en particular en categorías con patrones textuales
más evidentes y recurrentes, como spam, trabajo y educación,
en  estos  casos,  la  presencia  de  palabras  clave  comunes  y
estructuras lingüísticas semejantes favoreció el aprendizaje del
modelo, en contraste, categorías más amplias como “otros”
presentaron mayores retos debido a la variedad de contenidos
y la menor consistencia semántica de los mensajes.

Respecto  a  la  validación  global,  se  verificó  que  la

integración entre los distintos módulos del aplicativo opera
de manera coherente y estable, la conexión entre React y
FastAPI permitió una comunicación fluida entre la interfaz
y la lógica del sistema, mientras que PostgreSQL garantizó
un almacenamiento seguro de los datos procesados, además,
la conexión con Outlook a través de Microsoft facilitó el
trabajo con correos reales sin poner en riesgo la seguridad
de las credenciales del usuario

.
En cuanto a la calidad del software, se llevó a cabo un
examen del código fuente con la herramienta SonarCloud,
que  facilitó  la  evaluación  de  aspectos  vinculados  a  la
mantenibilidad,  la  seguridad  y  las  mejores  prácticas  de
programación, los resultados mostraron un nivel elevado de
calidad  en  el  código,  logrando  una  calificación  A  en
seguridad, sin hallazgos de vulnerabilidades críticas, errores
significativos  ni  problemas  de  fiabilidad  que  pudieran
perjudicar el rendimiento del aplicativo.

En  conjunto,  estas  evaluaciones  confirmaron  que  el
sistema  no  solo  satisface  los  requisitos  funcionales
inicialmente  establecidos,  sino  que  también  exhibe  una
arquitectura  técnica  sólida,  segura  y  lista  para  futuras
actualizaciones, asegurando así la factibilidad del aplicativo
como una solución viable para la clasificación automática
de correos electrónicos.

Fig.  3. Matriz de confusión

5

utilizando  herramientas  como  ProjectLibre,  Scrum  ligero  y
Kanban,  esta  organización  facilitó  la  trazabilidad  entre  las
necesidades iniciales del problema y la solución que finalmente
se implementó.

Desde el punto de vista técnico, se documentó la creación de la
aplicación web, diseñada con React en el frontend, FastAPI en el
backend, PostgreSQL como sistema de gestión de base de datos
y  Azure  como  entorno  de  despliegue  del  MVP,  también  se
detalló  la  integración  con  Microsoft  Outlook  a  través  de
Microsoft y OAuth 2. 0, así como el funcionamiento del modelo
de  clasificación automática y del chatbot implementado para
consultas rápidas sobre correos electrónicos.

Los  ensayos  realizados  y  los  resultados  obtenidos  fueron
presentados  de  manera  clara,  incluyendo  la  validación  del
modelo  de  aprendizaje  automático  mediante  métricas  de
rendimiento, el análisis de la matriz de confusión, la evaluación
funcional del sistema en su totalidad y el análisis de la calidad
del código con SonarCloud.

.
Desde la óptica de gestión, estos resultados son especialmente
relevantes  ya  que  este  módulo  se  orienta  a  la  eficiencia  de
procesos  internos  y  la  calidad  en  la  atención  al  cliente,  la
aplicación de modelos como SVC y Random Forest ofrece un
soporte  confiable  para  detectar  áreas críticas de operación y
servicio,  permitiendo a las organizaciones con calificaciones
bajas  intervenir  en  tiempos  de  respuesta,  cumplimiento  de
estándares o gestión de recursos, por otro lado, las empresas con
niveles altos pueden utilizar estas predicciones para consolidar su
ventaja  en  la  experiencia del cliente y la mejora continua, la
incorporación de machine learning en este módulo contribuye
directamente  a  la  generación  de  valor  agregado  y  a  la
sostenibilidad competitiva en el mercado.

Finalmente,  el  cuarto  objetivo  se  logró  a  través  de  la
creación del presente documento de grado, donde se exponen
de  forma  organizada,  clara  y  estructurada  todos  los
procedimientos llevados a cabo durante la implementación del
proyecto, esta etapa fue crucial, ya que permitió fortalecer
tanto  el  componente  de  investigación  como  el  desarrollo
tecnológico  realizado,  dejando  un  registro  formal  de cada
decisión  tomada,  los  progresos realizados y los resultados
conseguidos en el transcurso de diez meses de trabajo.

El modelo SVC alcanzó un desempeño sobresaliente en el
módulo de Operación y Gestión del Servicio, con una exactitud
del 98.88%, reforzada por valores de precisión, exhaustividad y
F1-score  prácticamente  idénticos  (≈0.99).  La  matriz  de
confusión muestra un comportamiento altamente confiable: la
clase  Medio  (674/676)  y  la  clase  Bajo  (120/120)  fueron
clasificadas con una exactitud casi perfecta, evidenciando la
capacidad del modelo para discriminar incluso en categorías
con menor representación en el conjunto de datos.

Se  documentaron  de  manera minuciosa los fundamentos
teóricos  que  respaldan  el  proyecto,  abarcando  el  marco
conceptual  vinculado  con  el  procesamiento  del  lenguaje
natural, el aprendizaje automático, la clasificación de texto, la
regresión logística, la representación TF-IDF, la autenticación
segura  a  través  de  OAuth  2.  0  y la utilización de chatbots
basados en reglas simples, además, se desarrolló un estado del
arte con estudios recientes que justificaron la viabilidad de la
propuesta y apoyaron técnicamente la selección de tecnologías
y metodologías empleadas.

Asimismo, se registró todo el proceso de análisis y diseño
del  sistema,  que  incluye  la  recolección  de  requisitos
funcionales y no funcionales, la identificación de los actores,
los  diagramas  UML,  la  arquitectura  cliente-servidor,  la
estructura de la base de datos y la planificación del proyecto

B.  Resultados frente a la pregunta problema

Frente a la pregunta de investigación: ¿Cómo desarrolla un
aplicativo  web  para la clasificación automática de correos
electrónicos que optimice la organización mediante técnicas
de  aprendizaje  automático  y  procesamiento  de  lenguaje
natural?, se demostró que es factible desarrollar una solución
práctica y útil mediante la fusión de tecnologías web actuales
con  modelos  de  aprendizaje  automático  enfocados  en  el
análisis  de  texto,  la  investigación  evidenció  que  la
automatización  de  actividades
la
organización del correo electrónico no solo es posible desde
un  punto de vista técnico, sino que también es esencial en
situaciones donde la cantidad de información recibida a diario
dificulta una gestión manual eficaz.

relacionadas  con

Durante el procedimiento del proyecto, se comprobó que la
integración del procesamiento de lenguaje natural (NLP) con

modelos  de  clasificación  supervisada  puede  mejorar
notablemente  cómo  los  usuarios  gestionan  sus  correos
electrónicos,  ya  que,  la  aplicación  diseñada  permite
examinar el contenido de cada mensaje recibido, reconocer
patrones  significativos dentro del texto y convertirlo en
representaciones numéricas mediante el método TF-IDF,
permitiendo  que  el algoritmo procese la información de
forma ordenada y utilizable.

Posteriormente,  estos  datos  son  clasificados  de  manera
automática mediante regresión logística, que fue elegida por
su alto rendimiento en tareas de clasificación textual, su
eficacia computacional y su facilidad para ser entendida,
gracias  a  esta  implementación, el sistema puede asignar
automáticamente categorías como salud, trabajo, educación,
spam,  urgente  y otras, facilitando una organización más
rápida, clara y eficiente de los correos

Además de la clasificación automática, el sistema integra
funciones  complementarias  que  aumentan  su  utilidad
práctica,  como  la  opción  de  corregir  manualmente  las
categorías cuando el modelo comete errores, la supervisión
de métricas de rendimiento por parte del administrador y la
inclusión  de  un  chatbot  sencillo  basado  en  reglas  que
facilita  consultas  rápidas sobre fechas, palabras clave o
categorías.

Asimismo, la conexión con servicios reales como Microsoft
Outlook  a  través  de  OAuth  2.0  permitió  confirmar  el
sistema  en  un  entorno  práctico  y  no  solo en escenarios
simulados, este aspecto representa una de las contribuciones
más significativas del proyecto, ya que trabajar con correos
auténticos permite observar el comportamiento del modelo
en situaciones diarias y demostrar que la solución sugerida
se puede implementar tanto en contextos institucionales
como personales, sin comprometer la seguridad de los datos
del usuario.

La  autenticación  segura  mediante  tokens  temporales  y
permisos  regulados  asegura  que  las  credenciales  no  se
almacenen  directamente  en  la  aplicación,  reforzando la
protección de la información personal y siguiendo buenas
prácticas de ciberseguridad. Este aspecto es especialmente
relevante en proyectos que manejan información sensible,
como el correo electrónico.

De esta forma, se llega a la conclusión de que la fusión de
procesamiento  del  lenguaje  natural  machine  learning  y
desarrollo web forma una solución eficaz para mejorar la
administración  de  correos  electrónicos  en  espacios
digitales, el proyecto demuestra que la inteligencia artificial
aplicada  a  problemas  diarios  puede  resultar  en mejoras
importantes  en  productividad,  organización  y  toma  de
decisiones,  particularmente  en  contextos  académicos  y
administrativos  donde  se  trabaja  constantemente  con
grandes volúmenes de información.

trabajo

realizado  prueba  que

Por  último,  el
la
automatización inteligente de procesos documentales no es
solo una tendencia tecnológica actual, sino una necesidad
cada vez mayor en las organizaciones contemporáneas, por
lo  tanto,  esta  propuesta  no  solo  aborda  un  problema
específico,  sino  que  también  abre  el  camino  a  futuras

6

mejoras,  escalabilidad  e  integración  con  otros  procesos,
consolidándose como una solución con un potencial real de
continuidad y desarrollo tecnológico.

V.  CONCLUSIONES
El desarrollo del software web para la clasificación automática
de  correos  electrónicos  demostró  que  la  utilización  de
metodologías de procesamiento de lenguaje natural y técnicas
de  aprendizaje automático es una alternativa efectiva para
mejorar  la  administración  de  grandes  cantidades  de  datos
digitales, al emplear TF-IDF para representar el texto y aplicar
regresión  logística  como  método de clasificación, se logró
automatizar tareas que generalmente requieren intervención
manual,  como  la  clasificación,  el  filtrado  y  la consulta de
correos  electrónicos,  lo  que  incrementó  notablemente  la
eficacia y el acceso a la información.

El  sistema  creado  logró  combinar  de  manera  efectiva
elementos  tecnológicos  como  frontend,  backend,  base  de
datos,  modelo  de  clasificación  y  conexión  con  servicios
externos, resultando en una herramienta eficiente que organiza
automáticamente los correos electrónicos, la integración con
Microsoft Outlook a través de OAuth 2.0 permitió trabajar con
correos reales, lo que aumentó el valor práctico del proyecto y
validó  su  funcionamiento  en  un  entorno  similar  al de una
aplicación que podría ser utilizada tanto institucionalmente
como a nivel personal.

la

de

Adicionalmente,
características
inclusión
complementarias como la corrección manual de categorías, el
seguimiento  de  métricas  por  parte  del  administrador  y  un
chatbot sencillo basado en reglas mejoró la experiencia del
usuario  y  amplió  las  funcionalidades  del  sistema,  estas
características ofrecen una mayor adaptabilidad al software y
permiten  que  el  modelo  se  perfeccione de forma continua
mediante el uso regular y la retroalimentación de los usuarios.

Los  resultados  obtenidos  en  las  pruebas  funcionales  y  el
análisis del código indican un elevado nivel de calidad en el
desarrollo,  destacando  especialmente  en  áreas  como  la
seguridad,  la  mantenibilidad y la estructura del sistema, la
evaluación  realizada  con  SonarCloud  evidenció  una  alta
calificación en seguridad, la ausencia de fallos críticos y un
bajo porcentaje de duplicación de código, lo que refleja la
implementación  de  buenas  prácticas  en  el  desarrollo  de
software y una organización técnica apropiada del proyecto.

En  líneas  generales,  el  proyecto  alcanza  el  objetivo
establecido, brindando una solución tecnológica que optimiza
la gestión del correo electrónico y demuestra la viabilidad real
de  la  inteligencia  artificial  en  contextos  académicos  y
prácticos, así mismo, establece una base sólida para futuras
mejoras, como el perfeccionamiento del chatbot, la utilización
de modelos de clasificación más avanzados o la expansión
hacia otros procesos de gestión documental, consolidando así
una  propuesta  con  potencial  para  crecer y continuar en el
ámbito universitario y profesional..

RECONOCIMIENTO

Un  agradecimiento  profundo

las
contribuciones que hicieron posible la conclusión exitosa de
esta investigación a la Docente e Ingeniera Ximena Acosta
Mesa, de la Facultad de Ingeniería de Sistemas y Computación

reconociendo  a

de  la  Universidad  de  Cundinamarca,  por  su  dirección
técnica, guía metodológica y asesoría experta, las cuales
resultaron  fundamentales  para  la  estructuración  y  el
riguroso manejo de la documentación y los resultados de
este proyecto de grado.

REFERENCIAS

7

machine learning-based approach. ICTMIM.

[14]Janiesch, C., Zschech, P., & Heinrich, K. (2021). Machine
learning and deep learning. Electronic Markets, 31(3), 685–695.

[15]Jayarekha, P. N., & P. N. (2023). Efficient spam email
classification using machine learning algorithms. CSITSS 2023
Proceedings.

[1]Bhalla, V. (2021). Automatic genre categorization of emails
into predefined categories using machine learning.

[16]Kaddoura, S., Popescu, D., & Hemanth, J. (2022). A
systematic review on machine learning models for online
learning and examination systems. PeerJ Computer Science.

[2]Braun, V., Clarke, V., & Hayfield, N. (2023). Thematic
analysis: A practical guide (2nd ed.). SAGE Publications.

[3]Brown, T. B., Mann, B., Ryder, N., Subbiah, M., Kaplan, J.
D., Dhariwal, P., et al. (2020). Language models are few-shot
learners. Advances in Neural Information Processing Systems,
33, 1877–1901.

[4]Choudhury, T., Kodabagi, M., & Um, J. S. (2021).
Improved email classification through enhanced data
preprocessing approach. Spatial Information Research, 29(4),
741–752.

[5]Córdoba-Cabús, A., Hidalgo-Arjona, M., & López-Martín,
Á. (2021). Cobertura de diarios en Twitter de las elecciones
autonómicas de Madrid 2021. El Profesional de la
Información, 30(6).

[6]Creswell, J. W., & Poth, C. N. (2023). Qualitative inquiry
and research design: Choosing among five approaches (5th
ed.). SAGE Publications.

[7]Denzin, N. K., & Lincoln, Y. S. (2024). The SAGE
handbook of qualitative research (6th ed.). SAGE
Publications.

[8]Devlin, J., Chang, M. W., Lee, K., & Toutanova, K. (2019).
BERT: Pre-training of deep bidirectional transformers for
language understanding. Proceedings of NAACL-HLT, 4171–
4186.

[9]Flick, U. (2022). Introducing research methodology:
Thinking your way through your research project (3rd ed.).
SAGE Publications.

[10]Guezzaz, A., Asimi, Y., & Azrour, M. (2021).
Mathematical validation of proposed machine learning
classifier for heterogeneous traffic and anomaly detection. Big
Data Mining and Analytics, 4(3), 225–233.

[11]Hina, M., Ali, M., Javed, A. R., Ghabban, F., Khan, L. A.,
& Jalil, Z. (2021). SeFACED: Semantic-based forensic
analysis and classification of e-mail data using deep learning.
IEEE Access, 9, 117030–117042.

[17]Kowsari, K., Meimandi, K. J., Heidarysafa, M., Mendu, S.,
Barnes, L., & Brown, D. (2019). Text classification algorithms:
A survey. Information, 10(4), 150.
https://doi.org/10.3390/info10040150

[18]Li, W., Ke, L., Meng, W., & Han, J. (2021). An empirical
study of supervised email classification in Internet of Things.
International Journal of Intelligent Systems.

[19]Marková, E., Bajtoš, T., Sokol, P., Mézesová, T., &
Pekarčík, P. (2021). Malicious emails classification based on
machine learning. Lecture Notes in Networks and Systems,
200(1), 45–56.

[20]Metsis, V., Androutsopoulos, I., & Paliouras, G. (2006).
Spam filtering with Naive Bayes: Which Naive Bayes? CEAS
Conference on Email and Anti-Spam.

[21]Mikolov, T., Chen, K., Corrado, G., & Dean, J. (2013).
Efficient estimation of word representations in vector space.
arXiv preprint arXiv:1301.3781.

[22]Miles, M. B., Huberman, A. M., & Saldaña, J. (2023).
Qualitative data analysis: A methods sourcebook (5th ed.).
SAGE Publications.

[23]Paulus, T., Lester, J., & Dempster, P. (2024). Digital tools
for qualitative research (2nd ed.). SAGE Publications.

[24]P. V., R., & M., P. (2021). Intelligent deep learning-based
bidirectional long short-term memory model for automated reply
of e-mail client prototype. Pattern Recognition Letters, 152, 46–
53.

[25]Radicati Group. (2021). Email statistics report, 2021–2025.
The Radicati Group, Inc.

[26]Raff, E., & Nicholas, C. (2018). Spam detection with deep
learning. Proceedings of the 2018 IEEE International
Conference on Data Mining Workshops, 1488–1494.

[27]Raza, M., Jayasinghe, N. D., & Muslam, M. (2021). A
comprehensive review on email spam classification using
machine learning algorithms. ICOIN.

[12]Iqbal, K., & Khan, M. S. (2022). Email classification
analysis using machine learning techniques. Applied
Computing and Informatics, 18(2), 203–211.

[28]Sebastiani, F. (2002). Machine learning in automated text
categorization. ACM Computing Surveys, 34(1), 1–47.

[13]Jain, V. (2025). Intelligent email spam detection: A

[29]Sheneamer, A. (2021). Comparison of deep and traditional

8

learning methods for email spam filtering. International
Journal of Advanced Computer Science and Applications,
12(1), 33–44.

[30]Silver, C., & Woolf, N. H. (2023). Qualitative analysis
using MAXQDA: The five-level QDA method (2nd ed.).
Routledge.

[31]Soni, D., Swadas, M., Gaudani, H., & Shah, J. (2024).
Automated email sorting in organizations: A machine
learning-based multi-class classification system. ICACRS.

[32]Tracy, S. J. (2023). Qualitative research methods:
Collecting evidence, crafting analysis, communicating impact
(2nd ed.). Wiley-Blackwell.

[33]Venegas, R. (2021). Aplicaciones de inteligencia artificial
para la clasificación automatizada de propósitos
comunicativos en informes de ingeniería. Revista Signos.

[34]Wahab, O. A., Mourad, A., Otrok, H., & Taleb, T. (2021).
Federated machine learning: Survey and future directions in
communication and networking systems. IEEE
Communications Surveys & Tutorials, 23(2), 1341–1371.

[35]Wever, M., Tornede, A., Mohr, F., & Hullermeier, E.
(2021). AutoML for multi-label classification: Overview and
empirical evaluation. IEEE Transactions on Pattern Analysis
and Machine Intelligence, 43(12), 4209–4221.

[42]Géron, A. (2022). Hands-on machine learning with scikit-
learn, keras, and tensorflow (3rd ed.). O’Reilly Media.

[43]Alpaydin, E. (2021). Machine learning (4th ed.). MIT Press.

[44]Jurafsky, D., & Martin, J. H. (2023). Speech and language
processing (3rd ed.). https://web.stanford.edu/~jurafsky/slp3/

[45]Saito, T., & Rehmsmeier, M. (2021). The precision-recall
plot is more informative than the ROC plot when evaluating
binary classifiers. PLOS ONE, 10(3).
https://doi.org/10.1371/journal.pone.0118432

[46]Kumar, V., & Singh, A. (2022). Chatbot systems and
applications: A review. International Journal of Advanced
Computer Science and Applications.

[47]Alsuwit, M., Haq, M. A., & Aleisa, M. A. (2024). Advancing
email spam classification using machine learning and deep
learning techniques. Engineering, Technology & Applied
Science Research, 14(2), 15023–15029.
https://doi.org/10.48084/etasr.7631

[48]Navya, Y. S., Pranathi, K., Srija, G., & Naaz, S. H. (2025).
Spam detection using machine learning: A logistic regression
approach. Zenodo. https://doi.org/10.5281/zenodo.15093547

[49]Ramírez, J. (2022). Building APIs with python and fastapi.
Packt Publishing.

[36]Zaizoune, M., Fakhri, Y., & Boulaknadel, S. (2023).
Automatic emails classification. WINCOM 2023 Conference
Proceedings.

[50]Bass, L., Clements, P., & Kazman, R. (2021). Software
architecture in practice (4th ed.). Addison-Wesley.

[51] Nicolás, S. L., & Mateo, L. A. (2020). Machine learning y
seguridad: detección de correos falsos y detección de intrusos.
Repositorio Institucional Séneca.
http://hdl.handle.net/1992/51480

[37]Zhang, M. L., & Zhou, Z. H. (2012). A review on multi-
label learning algorithms. IEEE Transactions on Knowledge
and Data Engineering, 26(8), 1819–1837.

[38]Congreso de la República de Colombia. (2012). Ley 1581
de 2012 por la cual se dictan disposiciones generales para la
protección de datos personales.
https://www.funcionpublica.gov.co/eva/gestornormativo/norm
a.php?i=49981

[39]Presidencia de la República de Colombia. (2013). Decreto
1377 de 2013 por el cual se reglamenta parcialmente la Ley
1581 de 2012.
https://www.funcionpublica.gov.co/eva/gestornormativo/norm
a.php?i=53646

[40]Congreso de la República de Colombia. (2009). Ley 1273
de 2009 por medio de la cual se modifica el Código Penal y se
crea el bien jurídico de la protección de la información y los
datos.
https://www.funcionpublica.gov.co/eva/gestornormativo/norm
a.php?i=34492

[41]Congreso de la República de Colombia. (1999). Ley 527
de 1999 por medio de la cual se define y reglamenta el acceso
y uso de los mensajes de datos y el comercio electrónico.
https://www.funcionpublica.gov.co/eva/gestornormativo/norm
a.php?i=4276

