# Calendarios compartidos en ingeniería

Trabajo de investigación — IV unidad. Universidad Nacional de Huancavelica.
Asignatura: Herramientas Tecnológicas para Ingeniería. Docente: Ing. Enrique Huaylinos Gonzales.

## Objetivo
Comparar Google Calendar, Microsoft Outlook Calendar y TimeTree mediante un cronograma común para un prototipo universitario de registro de incidencias. Los siete eventos contienen datos de demostración y fechas ilustrativas (14–20 de diciembre de 2026, hora peruana UTC−5).

## Reproducir la práctica
1. Descargar `ejemplos/cronograma.ics` y `ejemplos/actividades.csv`.
2. Crear una agenda de prueba en cada plataforma con tres cuentas independientes. Seguir las guías de [Google Calendar](google-calendar/README.md), [Outlook](outlook-calendar/README.md) y [TimeTree](timetree/README.md).
3. Ejecutar el [protocolo](comparacion/protocolo.md) y rellenar `comparacion/resultados.csv`.
4. Guardar capturas anonimizadas en `evidencias/`.
5. Ejecutar `python scripts/validar.py` desde la raíz. Solo comprueba la coherencia de los archivos locales; no prueba los servicios en línea.

## Estructura
- `ejemplos/`: calendario ICS y datos CSV.
- `google-calendar/`, `outlook-calendar/`, `timetree/`: procedimientos reproducibles.
- `comparacion/`: criterios y registro de pruebas.
- `evidencias/`: instrucciones para capturas reales.
- `scripts/`: validador local sin dependencias externas.
- `.github/workflows/`: automatización propuesta para validar los archivos en GitHub Actions.

## Publicación en GitHub
1. Crear un repositorio público vacío llamado `calendarios-compartidos-ingenieria` en https://github.com/new (sin README inicial).
2. Descomprimir el ZIP, abrir una terminal en la carpeta raíz y ejecutar:

```bash
git init -b main
git add .
git commit -m "Agregar ejemplos reproducibles de calendarios"
git remote add origin https://github.com/TU-USUARIO/calendarios-compartidos-ingenieria.git
git push -u origin main
```

3. En Settings > Collaborators, invitar a los compañeros. Cada uno acepta desde su cuenta.
4. Cada compañero clona el repositorio y trabaja en una rama distinta. Por ejemplo:

```bash
git clone https://github.com/TU-USUARIO/calendarios-compartidos-ingenieria.git
cd calendarios-compartidos-ingenieria
git switch -c docs/google-calendar
# Editar la guía y agregar capturas anonimizadas.
git add google-calendar evidencias comparacion
git commit -m "Documentar prueba de Google Calendar"
git push -u origin docs/google-calendar
```

5. Abrir un pull request en GitHub. Otro integrante revisa y, si corresponde, integra a `main`. Repetir con ramas `docs/outlook-calendar` y `docs/timetree`.
6. Verificar el estado de Actions y compartir la URL pública con el docente.

## Estado de pruebas
Los archivos de ejemplo están preparados para la práctica. Las pruebas con las plataformas, las capturas, la publicación remota y la ejecución de Actions quedan pendientes hasta que el equipo las realice con sus cuentas. No publicar correos, contraseñas, invitaciones privadas, datos personales ni calendarios reales.
