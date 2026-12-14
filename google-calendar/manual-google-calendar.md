# Manual práctico de Google Calendar

## Objetivo

Reproducir el caso práctico de planificación grupal del proyecto UNH con tres cuentas institucionales. Usar la zona horaria de Perú (UTC−5).

## 1. Crear el calendario

1. Acceder a [Google Calendar](https://calendar.google.com/) desde el navegador.
2. Abrir Configuración y localizar Añadir calendario → Crear un calendario.
3. Asignar el nombre `Proyecto colaborativo de Ingeniería de Sistemas - UNH`, una descripción del propósito y la zona horaria de Perú.
4. Guardar el nuevo calendario. Si ya existe, reutilizarlo.

## 2. Importar los eventos del repositorio

1. Desde la rama del proyecto, abrir [cronograma.ics](../ejemplos/cronograma.ics) y descargar el archivo original.
2. En Google Calendar, acceder a Configuración → Importar y exportar.
3. Seleccionar el archivo `.ics` y elegir el calendario del proyecto, no el personal.
4. Importar una sola vez y verificar el número de eventos y sus horas frente a [actividades.csv](../ejemplos/actividades.csv).

La importación no incorpora invitados ni videoconferencias de origen. Tampoco mantiene sincronizada la copia con GitHub. Véase la referencia [3](referencias.md).

## 3. Compartir con los integrantes

1. Abrir los ajustes del calendario del proyecto y entrar en Compartido con.
2. Incorporar las dos cuentas de los compañeros mediante Añadir personas y grupos.
3. Conceder el permiso de edición y visualización de detalles, sin delegar la administración del uso compartido.
4. Solicitar que acepten la invitación y comprueben el calendario desde sus propias cuentas.
5. Mantener desactivado el acceso público y, si no se necesita y la política institucional lo permite, desactivar el acceso a toda la organización.

![Configuración de permisos](../evidencias/google-calendar/01-permisos-calendario.png)

## 4. Programar una reunión

Crear un evento en la agenda compartida con estos datos de la demostración realizada:

| Campo | Valor |
|---|---|
| Título | Reunión de coordinación del proyecto UNH |
| Fecha | 14/12/2026 |
| Horario original | 17:00–18:00, hora de Perú |
| Invitados | Tres integrantes del proyecto |
| Videoconferencia | Google Meet |
| Aviso | 10 minutos antes, configurado en la cuenta del participante |

Desmarcar Todo el día para indicar horas. Elegir el calendario compartido, añadir invitados, generar la videoconferencia y guardar. Si se ofrece enviar actualizaciones, confirmar el envío. En la demostración también se activó la edición por invitados.

![Detalles del evento y aviso](../evidencias/google-calendar/02-reunion-meet-recordatorio.png)

![Permiso de edición del evento](../evidencias/google-calendar/03-permiso-editar-evento.png)

## 5. Probar el trabajo colaborativo

El integrante A crea la reunión. El integrante B abre el evento desde su propia cuenta y cambia las horas a 17:30–18:30. Después de guardar, A comprueba si aparecen las horas actualizadas. Se debe registrar el resultado y, en futuras pruebas controladas, medir el tiempo entre el guardado y la aparición del cambio. El integrante C puede crear una actividad adicional para comprobar que también se propaga.

## 6. Registrar las pruebas y restaurar la agenda

Documentar resultados, condiciones y limitaciones en [pruebas-google-calendar.md](pruebas-google-calendar.md). Para completar el protocolo común, realizar los ensayos pendientes de lectura, recepción de aviso y actualización del archivo externo; no declarar éxitos sin verificarlos. Si las modificaciones son temporales, acordar con el equipo la restauración de los horarios.

Guardar en GitHub solo evidencias anonimizadas. Conservar los enlaces de acceso únicamente en los canales privados del grupo.
