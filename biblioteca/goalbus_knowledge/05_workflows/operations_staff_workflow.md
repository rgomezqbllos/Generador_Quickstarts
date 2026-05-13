# Operations: Staff Workflow

## Propósito funcional
Explica cómo el área operativa gestiona las asignaciones de conductores *después* de Rostering pero *antes* del día real (en el horizonte planificado).

## Dónde se usa dentro de la suite
- Bloque: Operaciones
- Módulo principal: Operaciones -> Calendario de personal
- Usuario principal: Coordinador de Personal, Despachador
- Antes de: Real Time
- Después de: Rostering

## Flujo funcional
1. **Recibir soluciones de Rostering:** Consultar el calendario con las asignaciones liberadas.
2. **Revisar calendario de personal:** Identificar huecos descubiertos o sobrecarga de conductores.
3. **Ajustar asignaciones futuras:** Cubrir vacantes ocasionadas por nuevas ausencias de corto/mediano plazo.
4. **Gestionar la cobertura:** Validar que el 100% de los servicios de la próxima semana tienen un conductor asignado con licencia válida y descanso suficiente.

## Conceptos clave
- **Ajustes operativos vs. Planificación:** No se reconstruye la solución de Rostering entera, solo se hacen parches (cambios puntuales) por alteraciones operativas.

## Errores comunes
- Romper el descanso de un conductor intentando cubrir un hueco a última hora.
