# Protocolo de pruebas
Las pruebas son propuestas; no registrar resultados sin ejecutarlas. Usar la misma agenda de siete eventos y zona horaria Lima, UTC−5. A administra, B modifica, C observa y registra. Cada integrante utiliza su propia cuenta.

| ID | Acción | Resultado esperado |
|---|---|---|
| P01 | Crear calendario y cargar datos | 7 eventos con horario correcto |
| P02 | Compartir agenda | B y C consultan los eventos |
| P03 | B cambia el evento de revisión técnica | C observa el cambio; medir segundos |
| P04 | Dar permiso de solo lectura, si existe | La cuenta lectora no puede editar |
| P05 | Crear evento de prueba cercano y configurar recordatorio | Notificación observable |
| P06 | Cambiar la fuente externa o archivo original tras importar | Registrar si la copia se actualiza; no asumir sincronización |

Estados: `PENDIENTE`, `APROBADA`, `FALLIDA`, `NO_APLICA`, `NO_OBSERVADA`. En P03 observar durante cinco minutos como máximo y documentar si no se observa el cambio; esto no implica que nunca sincronice. Para P05 anotar permisos de notificación del dispositivo. Registrar fechas, tipo de cuenta, dispositivo y evidencia. Restaurar los cambios y eliminar la actividad temporal. No usar datos personales en las capturas.

Tasa de aprobación = aprobadas / aplicables ejecutadas × 100. Excluir pruebas pendientes o no aplicables y documentar la regla utilizada para no observadas. Calcular solo después de ejecutar pruebas.
