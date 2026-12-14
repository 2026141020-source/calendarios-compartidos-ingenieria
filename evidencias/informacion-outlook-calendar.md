# Microsoft Outlook Calendar: herramienta de calendario compartido

**Proyecto:** Estudio comparativo de herramientas de calendario compartido aplicadas a proyectos de Ingeniería de Sistemas — UNH.

**Responsable de la implementación y revisión:** Sánchez Pérez Jhon Nilton.

## 1. Definición y propósito

Outlook Calendar es la función de calendario de Microsoft Outlook. Permite administrar actividades, citas y reuniones, así como compartir calendarios con otros usuarios. En un proyecto universitario facilita la coordinación de horarios y compromisos.

## 2. Funcionalidades

- Crear y modificar eventos con fechas y horas de inicio y fin.
- Organizar reuniones e invitar a participantes.
- Gestionar calendarios separados para actividades personales y grupales.
- Configurar recordatorios y reuniones recurrentes.
- Compartir calendarios con permisos de consulta o edición, según la cuenta y las políticas de la organización.
- Importar eventos desde archivos iCalendar (.ics).
- Utilizar funciones de programación y reuniones en línea cuando estén disponibles para la cuenta.

## 3. Trabajo colaborativo

El propietario puede compartir un calendario del proyecto con sus compañeros. El acceso de edición permite que otros integrantes colaboren en el calendario. La disponibilidad de permisos y funciones depende del tipo de cuenta (personal o institucional). Es importante distinguir la invitación a una reunión de la autorización para editar un calendario completo.

## 4. Relación con GitHub

El repositorio contiene el cronograma común en `ejemplos/cronograma.ics`, los datos CSV y un programa Python que valida su coherencia. Outlook utiliza el archivo ICS como entrada para la prueba de interoperabilidad. Importar el archivo no establece una sincronización automática entre GitHub y Outlook. Las pruebas y evidencias se documentan en la rama `feature/outlook-calendar` para su posterior integración en `main`.

## 5. Aplicación en Ingeniería de Sistemas

Un equipo de desarrollo puede programar reuniones de requisitos, revisiones de código, pruebas, entregas y presentaciones. El calendario complementa a GitHub: Outlook organiza el tiempo y los compromisos; GitHub conserva archivos, cambios, código y documentación técnica.

## 6. Ventajas y limitaciones

| Ventajas potenciales | Limitaciones que se deben considerar |
|---|---|
| Organización de horarios y reuniones | Depende de la participación del equipo |
| Gestión de permisos | Las políticas institucionales pueden restringir el acceso |
| Intercambio mediante ICS | La importación es una copia, no una conexión dinámica |
| Integración con el entorno Microsoft | Algunas funciones dependen de la cuenta o licencia |
| Recordatorios y recurrencia | La recepción de avisos depende de la configuración |

## 7. Seguridad y privacidad

Compartir solo con el equipo, aplicar el permiso mínimo necesario y evitar publicar invitaciones, enlaces de reuniones, datos de cuentas o calendarios privados. En un repositorio público, subir únicamente capturas revisadas.

## 8. Conclusión preliminar

Outlook Calendar ofrece funcionalidades pertinentes para la coordinación académica y profesional. Su desempeño frente a Google Calendar y TimeTree deberá evaluarse con los resultados observados; no se establece una herramienta ganadora antes de completar las pruebas.

## Fuentes

Consultar [referencias.md](referencias.md). Para la comprobación experimental, consultar [pruebas-outlook-calendar.md](pruebas-outlook-calendar.md).
