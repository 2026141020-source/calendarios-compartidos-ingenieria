# Herramientas de calendario compartido

## Universidad Nacional de Huancavelica

**Facultad:** Ingeniería Electrónica - Sistemas  
**Escuela Profesional:** Ingeniería de Sistemas  
**Asignatura:** Herramientas Tecnológicas para Ingeniería  
**Docente:** Ing. Enrique Huaylinos Gonzales  
**Unidad:** IV - Plataformas colaborativas  
**Tema:** 05 - Herramientas de calendario compartido  
**Periodo académico:** 2026-II

## Integrantes

| Integrante | Responsabilidad |
|---|---|
| Quinto Soto Antoni | Google Calendar y administración del repositorio |
| Sánchez Pérez Jhon Nilton | Microsoft Outlook Calendar |
| Vilcarano Poma Mijael | TimeTree |

## Descripción del proyecto

El presente proyecto desarrolla un estudio comparativo de herramientas de calendario compartido, orientado a mejorar la planificación, organización, comunicación y coordinación de equipos en proyectos de Ingeniería de Sistemas.

## Objetivo general

Evaluar las funcionalidades, ventajas, limitaciones, interoperabilidad y capacidades de colaboración de Google Calendar, Microsoft Outlook Calendar y TimeTree.

## Tecnologías utilizadas

- Google Calendar.
- Microsoft Outlook Calendar.
- TimeTree.
- Git y GitHub.
- Python.
- GitHub Actions.
- Formatos ICS, CSV, Markdown y YAML.

## Estructura del repositorio

| Directorio | Contenido |
|---|---|
| [google-calendar](google-calendar/) | Investigación e implementación de Google Calendar |
| [outlook-calendar](outlook-calendar/) | Investigación de Outlook Calendar |
| [timetree](timetree/) | Documentación de TimeTree |
| [comparacion](comparacion/) | Protocolo y resultados comparativos |
| [ejemplos](ejemplos/) | Archivos funcionales ICS y CSV |
| [evidencias](evidencias/) | Evidencias de las pruebas prácticas |
| [scripts](scripts/) | Programa de validación en Python |
| [.github/workflows](.github/workflows/) | Automatización mediante GitHub Actions |

## Ejemplo funcional

El proyecto dispone de un cronograma de siete eventos académicos en formato ICS y CSV.

- [Descargar o consultar cronograma ICS](ejemplos/cronograma.ics)
- [Consultar actividades CSV](ejemplos/actividades.csv)
- [Consultar protocolo de evaluación](comparacion/protocolo.md)
- [Consultar resultados experimentales](comparacion/resultados.csv)

El archivo ICS permite intercambiar eventos entre aplicaciones compatibles.

## Validación automatizada

El programa desarrollado en Python verifica la coherencia de los identificadores, títulos, descripciones y horarios de los eventos.

Para ejecutar la validación localmente, desde la raíz del repositorio:

`python scripts/validar.py`

GitHub Actions permite automatizar esta validación cuando se realizan cambios en el repositorio.

## Metodología de trabajo colaborativo

Cada integrante desarrolla sus aportes en una rama independiente:

- `feature/google-calendar`
- `feature/outlook-calendar`
- `feature/timetree`

Los aportes se registran mediante commits y se revisan mediante Pull Requests antes de integrarse en la rama principal `main`.

## Resultados

En Google Calendar se confirmó la importación de siete eventos, la configuración de permisos, la edición colaborativa y la sincronización entre cuentas.

Los resultados detallados de las tres plataformas se registran en el directorio de comparación, diferenciando las pruebas verificadas de aquellas pendientes de comprobación.

## Aplicación en Ingeniería de Sistemas

Las herramientas de calendario compartido permiten organizar reuniones, planificar actividades de desarrollo, coordinar equipos y controlar fechas de entrega.

GitHub complementa estas actividades mediante el control de versiones, la documentación técnica y la automatización de pruebas.

## Conclusión

La combinación de calendarios compartidos y herramientas de control de versiones facilita la organización y el desarrollo colaborativo de proyectos tecnológicos.

Universidad Nacional de Huancavelica - Ingeniería de Sistemas - 2026.
