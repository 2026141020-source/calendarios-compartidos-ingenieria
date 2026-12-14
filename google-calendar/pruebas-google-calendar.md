# Pruebas de funcionamiento — Google Calendar

## 1. Condiciones

- Fecha de ejecución: 13 de diciembre de 2026 (hora de Perú).
- Entorno: navegador en computadora y cuentas institucionales UNH.
- Equipo: tres integrantes, identificados como A, B y C.
- Calendario: Proyecto colaborativo de Ingeniería de Sistemas - UNH.
- Datos de referencia: siete eventos en el archivo [cronograma.ics](../ejemplos/cronograma.ics).
- El ensayo de edición se realizó sobre una reunión adicional del 14 de diciembre, en lugar de la revisión técnica del 18 de diciembre definida en el protocolo inicial. Se conserva esta diferencia para que la comparación sea transparente.

## 2. Resultados observados y comunicados

| Prueba | Resultado | Alcance de la evidencia |
|---|---|---|
| P01: creación e importación | Calendario creado; importación de 7/7 comunicada como exitosa por A. | Captura del menú de importación, no del mensaje de éxito. Horarios de los siete eventos no verificados individualmente. |
| P02: compartir agenda | Permisos de edición concedidos a B y C; acceso de B demostrado. | Captura 01. No se conserva una captura individual de C consultando la agenda. |
| P03: modificación y sincronización | B cambió la reunión de 17:00–18:00 a 17:30–18:30; A confirmó que recibió la actualización. | Capturas 04 y 05 muestran el horario anterior y la edición por B. No se dispone de captura posterior de A ni de medición en segundos. |
| P04: acceso de solo lectura | Pendiente de comprobar el rechazo de una edición con una cuenta lectora. | La configuración de permisos no prueba por sí sola esta restricción. |
| P05: recordatorio | Aviso de 10 minutos configurado. | Captura 02. La recepción efectiva del aviso no se observó. |
| P06: cambios en el archivo externo | Pendiente de ensayo. | La documentación oficial distingue importación de sincronización. |
| Integración con Meet | Videoconferencia añadida a la reunión de prueba. | Captura 02. No se verifica la asistencia a esa reunión futura. |

No se dispone de una medición cuantitativa de latencia. Tampoco se conserva una evidencia individual de la creación de una actividad adicional por C. No se calcula una tasa global de aprobación con pruebas incompletas.

## 3. Evidencias

Las siguientes imágenes son recortes de capturas reales del trabajo. Los bloques opacos protegen nombres, correos, enlaces y otros datos privados. No son simulaciones.

### E01. Calendario compartido y permisos

![E01: permisos de los integrantes](../evidencias/google-calendar/01-permisos-calendario.png)

### E02. Reunión con videoconferencia y recordatorio

![E02: detalles de la reunión](../evidencias/google-calendar/02-reunion-meet-recordatorio.png)

### E03. Permiso de edición de invitados

![E03: permiso de edición](../evidencias/google-calendar/03-permiso-editar-evento.png)

### E04. Horario original en el calendario compartido de A

![E04: reunión de 17 a 18](../evidencias/google-calendar/04-evento-antes.png)

### E05. Modificación desde la cuenta de B

![E05: edición de 17:30 a 18:30](../evidencias/google-calendar/05-edicion-otra-cuenta.png)

Esta captura muestra la edición antes de guardar. La posterior aparición del horario actualizado en A fue confirmada verbalmente por A; no se conserva una imagen de esa etapa.

### E06. Pantalla de importación

![E06: menú de importación](../evidencias/google-calendar/06-pantalla-importacion.png)

Es evidencia del procedimiento, no de la cantidad importada.

## 4. Conclusión

El equipo comprobó que un segundo participante puede editar un evento compartido y que el cambio se refleja en la cuenta del propietario. Esta observación respalda el uso de Google Calendar para coordinar el proyecto. Quedan pendientes las comprobaciones estrictas del protocolo común; se recomienda completarlas antes de formular una comparación cuantitativa entre plataformas.
