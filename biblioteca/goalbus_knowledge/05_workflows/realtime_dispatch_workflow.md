# Real Time & Dispatch Workflow

## Propósito funcional
La "Sala de Urgencias" de la operación. Aquí se gestiona el caos del día a día (hoy). El foco es asegurar que el servicio salga a la calle y recuperar el control ante imprevistos.

## Dónde se usa dentro de la suite
- Bloque: Real Time (RT)
- Módulo principal: Operaciones -> Vista de viajes / Operaciones Diarias
- Usuario principal: Despachador (Dispatcher), Centro de Control
- Antes de: Nóminas y retroalimentación
- Después de: Operaciones sobre Horizonte Planificado

## Flujo funcional
1. **Monitorear el inicio de la jornada:** Verificación de conductores que han fichado y vehículos que han salido.
2. **Gestionar incidencias inmediatas:** Conductores que no se presentan ("No show"), vehículos averiados en arranque.
3. **Task Splitting (División de tareas):** Si un autobús se avería a medio camino, se divide la tarea. La parte realizada se paga al conductor 1, la no realizada se envía al pool de tareas pendientes.
4. **Reasignación en caliente:** Asignar conductores de retén (reserva) a los servicios caídos.
5. **Registro de cambios (Trazabilidad):** Todo cambio debe quedar registrado con el motivo para futuras auditorías y correcto pago de nóminas.
6. **Cierre de día operativo:** Consolidación de lo ejecutado para enviarlo a liquidación de pagos e indicadores (KPIs).

## Errores comunes
- Tratar de optimizar rutas para el próximo mes desde esta vista.
- Hacer un cambio operativo sin registrar el motivo, lo que corrompe la auditoría.
