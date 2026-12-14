# Google Calendar: herramienta de calendario compartido

**Proyecto:** Estudio comparativo de herramientas de calendario compartido aplicadas a Ingeniería de Sistemas — UNH, IV Unidad de Herramientas Tecnológicas para Ingeniería.

**Responsable:** integrante A, encargado de Google Calendar.

## 1. Definición y finalidad

Google Calendar es una aplicación de calendario digital que permite programar actividades, organizar horarios y coordinar reuniones. Un calendario compartido centraliza la agenda de un grupo y facilita que las personas autorizadas consulten o modifiquen sus eventos [1, 2]. En nuestro proyecto lo utilizamos para coordinar a tres estudiantes que investigan Google Calendar, Outlook Calendar y TimeTree.

## 2. Funciones principales

| Función | Aplicación al proyecto |
|---|---|
| Eventos con fecha y hora | Establecer reuniones y plazos de trabajo. |
| Calendarios compartidos | Mantener una agenda común. |
| Permisos | Distinguir acceso de consulta, edición y administración. |
| Invitaciones | Coordinar asistentes y consultar sus respuestas. |
| Google Meet | Incorporar una videoconferencia a una reunión. |
| Notificaciones | Configurar avisos previos según cada cuenta. |
| Importación ICS/CSV | Reutilizar datos de calendario provenientes de archivos compatibles. |

Las funciones de creación, uso compartido e invitaciones se describen en las fuentes [1–4]. La programación de videollamadas y los avisos se documentan en [5, 6].

## 3. Colaboración, sincronización y permisos

Un calendario compartido permite trabajar sobre una agenda común sin mantener manualmente tres archivos independientes. El propietario determina el nivel de acceso. Los permisos de consulta no equivalen a los de edición, y editar eventos no implica administrar el uso compartido [2]. En una cuenta institucional también pueden existir restricciones del administrador.

En nuestra experiencia configuramos a dos compañeros con permiso de edición. El integrante B abrió una reunión del calendario grupal y modificó su horario; el integrante A confirmó que el nuevo horario apareció en su propia cuenta. Esto demuestra la propagación de un cambio en esta prueba concreta, pero no permite estimar el tiempo promedio de sincronización ni garantizar el mismo comportamiento en cualquier conexión.

## 4. Integración con otras herramientas

Google Calendar permite añadir participantes y programar una videoconferencia mediante Google Meet [4, 5]. También dispone de opciones para importar eventos desde archivos ICS y CSV [3]. La importación no equivale a una sincronización permanente y no transfiere los datos de invitados ni de conferencia de los eventos originales [3].

En este proyecto el repositorio GitHub contiene `ejemplos/cronograma.ics`, `ejemplos/actividades.csv` y `scripts/validar.py`. El script verifica la coherencia del cronograma y GitHub Actions automatiza su ejecución. El archivo ICS se descarga del repositorio y se importa manualmente en Google Calendar. Las capturas y los resultados se registran de vuelta en GitHub. No se ha implementado una integración por API ni un sistema que actualice automáticamente los eventos desde GitHub.

## 5. Aplicación en Ingeniería de Sistemas

Una agenda común puede apoyar la planificación de requisitos, el diseño, la implementación, las revisiones técnicas y la presentación de un producto. El calendario sirve para coordinar las fechas y las reuniones; GitHub sirve para documentar y versionar los archivos del proyecto. Ambas funciones se complementan, pero el calendario no reemplaza el control de versiones ni una herramienta de seguimiento detallado de incidencias.

## 6. Ventajas y limitaciones

| Ventajas | Limitaciones y precauciones |
|---|---|
| Agenda centralizada y coordinación grupal. | Requiere cuentas y acceso adecuados para colaborar. |
| Edición compartida con permisos. | Los permisos dependen del propietario y de las políticas institucionales. |
| Reuniones con videoconferencia. | La configuración del acceso a reuniones debe protegerse. |
| Reutilización de agendas mediante ICS. | La importación es una copia puntual, no una conexión en tiempo real. |
| Configuración de avisos. | Los avisos son personales y su recepción depende de la configuración y el dispositivo. |

No publicamos enlaces de invitación, códigos de reuniones, correos ni identificadores privados en el repositorio público.

## 7. Conclusión

Google Calendar resultó útil para una demostración de organización y edición compartida en un equipo académico de tres integrantes. El intercambio de archivos y el control de versiones en GitHub aportan trazabilidad al procedimiento. La comparación definitiva con Outlook Calendar y TimeTree debe incorporar los resultados reales de las tres plataformas y reconocer las pruebas que todavía no se realizaron o midieron.

**Documentación complementaria:** [Manual](manual-google-calendar.md) · [Pruebas](pruebas-google-calendar.md) · [Referencias](referencias.md).
