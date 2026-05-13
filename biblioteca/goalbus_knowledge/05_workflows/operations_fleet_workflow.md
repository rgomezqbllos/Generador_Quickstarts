# Operations: Fleet Workflow

## Propósito funcional
Explica cómo el área operativa gestiona los vehículos físicos (activos reales) asignándolos al trabajo planificado que fue liberado por Scheduling. Ocurre dentro del horizonte planificado, antes del día en curso.

## Dónde se usa dentro de la suite
- Bloque: Operaciones (O1 a O6)
- Módulo principal: Operaciones
- Usuario principal: Gestor de Flota, Director de Operaciones
- Antes de: Real Time (Ejecución diaria)
- Después de: Scheduling y Rostering

## Conceptos clave
- **Asignación Física:** Aquí se define qué matrícula/autobús en concreto realizará un bloque de trabajo.
- **Preparación Pre-Operativa:** Se resuelven conflictos como autobuses en mantenimiento programado.

## Flujo funcional
1. **Recibir el trabajo planificado:** Visualizar la necesidad de flota generada desde Scheduling para los próximos días/semanas.
2. **Navegar a la Vista de Asignación de Vehículos:** Abrir la interfaz principal donde se cruza la necesidad teórica con el inventario físico disponible en el depósito correspondiente.
3. **Ejecutar Asignación:**
   - Puede hacerse mediante el motor de asignación automática de GoalBus, que procesa las reglas operativas y logísticas.
   - O mediante ajustes manuales preventivos (asignación manual futura).
4. **Revisar conflictos y cobertura:** Detectar servicios sin vehículo asignado, solapamientos físicos (un bus asignado a dos sitios a la vez) o incompatibilidades (un bus eléctrico en ruta muy larga).
5. **Realizar ajustes futuros:** Reasignar vehículos para optimizar el estado de la flota antes del día de operación.
6. **Validar preparación operativa:** Asegurar que todo el trabajo del horizonte de planificación inmediato tiene cobertura de flota viable.

## Dependencias
Antes de usar este flujo, debe existir:
1. Una programación sólida liberada por Scheduling.
2. Un inventario de flota (vehículos con su estado de mantenimiento actualizado).

## Errores comunes
- Tratar de resolver averías repentinas que ocurren *hoy* en la calle usando este flujo. (Eso debe hacerse en Real Time).
- Ignorar las advertencias de incompatibilidad física durante la asignación manual.

## Cómo se usaría en una QuickStart
Es la base para las QuickStarts O1 a O6. Le dice al redactor que debe enfocarse en "horizonte futuro" y no en "emergencias del día", limitando el tono al de una gestión preparatoria.
