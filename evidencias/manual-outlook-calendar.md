# Manual de implementación de Outlook Calendar (web)

**Responsable de ejecutar y verificar las pruebas:** Sánchez Pérez Jhon Nilton.

Las etiquetas pueden variar entre Outlook.com (cuenta personal) y Outlook en la web (cuenta institucional).

## 1. Preparación

1. Entrar en https://outlook.live.com/calendar/ con una cuenta de Microsoft. Para una cuenta institucional de Microsoft 365, usar el acceso correspondiente a esa organización.
2. Abrir la sección Calendario.
3. En Agregar calendario, buscar la opción de crear un calendario vacío, si está disponible, y asignarle el nombre `Proyecto colaborativo de Ingeniería de Sistemas - UNH`.
4. Verificar la zona horaria de Perú (UTC-05:00).

## 2. Importación del cronograma común

1. Descargar el archivo original [cronograma.ics](../ejemplos/cronograma.ics) desde GitHub.
2. En Outlook, abrir Agregar calendario y elegir la carga desde archivo.
3. Seleccionar el ICS y el calendario del proyecto como destino.
4. Confirmar la importación y contar los eventos visibles. Se esperan siete; anotar el resultado observado.
5. Revisar títulos y horas respecto al CSV original. No repetir la carga sin verificar antes si existen duplicados.

## 3. Compartir el calendario

1. Localizar el calendario del proyecto y abrir la opción de compartir (o la configuración de calendarios compartidos).
2. Añadir las cuentas de Microsoft de Antoni y Mijael, sin publicar una URL de acceso.
3. Seleccionar el permiso de edición, si está disponible y es apropiado.
4. Solicitar a ambos que acepten la invitación y abran el calendario compartido.
5. Si la cuenta no admite estos permisos o la invitación no se acepta, registrar la limitación real.

## 4. Crear un evento de prueba

- Título: Reunión de coordinación del proyecto UNH — prueba Outlook.
- Fecha y hora: acordadas con el equipo; duración inicial de 60 minutos.
- Calendario: el del proyecto.
- Recordatorio: 10 minutos antes, si la opción está disponible.
- Invitados: los otros dos integrantes, si corresponde.
- Reunión en línea: comprobar si Outlook ofrece la opción de Teams para esa cuenta; no es indispensable para probar un calendario compartido.

Guardar o enviar el evento. Registrar la configuración y distinguirla de la recepción efectiva del recordatorio.

## 5. Probar edición y sincronización

1. Pedir a un compañero que abra el evento desde su propia cuenta y cambie su hora de inicio y fin, manteniendo la duración.
2. El propietario comprueba si el cambio aparece en su vista y anota si necesitó actualizar la página.
3. Registrar el tiempo únicamente si se mide con un cronómetro. Si no se mide, escribir `No medido`.
4. Pedir al tercer integrante que cree un evento nuevo en el calendario compartido y verificar su aparición en otra cuenta.
5. Si es posible, probar un permiso de solo lectura y confirmar si bloquea la edición; restaurar después el permiso acordado.

## 6. Documentación

Completar [pruebas-outlook-calendar.md](pruebas-outlook-calendar.md) y [resultados-outlook-calendar.csv](resultados-outlook-calendar.csv). Incorporar imágenes reales y revisadas en [evidencias/outlook-calendar](../evidencias/outlook-calendar/). No incluir contraseñas, correos privados, enlaces de acceso, PIN ni identificadores de sesión.

## 7. Publicación en GitHub

Subir las carpetas `outlook-calendar` y `evidencias` desde la raíz de la rama `feature/outlook-calendar`, registrar un commit propio y abrir un Pull Request con destino `main`. La integración corresponde al procedimiento acordado por el grupo.

Documentación de Microsoft: [referencias.md](referencias.md).
