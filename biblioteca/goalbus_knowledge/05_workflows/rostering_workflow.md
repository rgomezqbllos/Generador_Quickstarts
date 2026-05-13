# Rostering Workflow

## Propósito funcional
Explica el flujo para asignar el trabajo abstracto (liberado por Scheduling) a la plantilla de conductores reales. Convierte tareas sin nombre en turnos asignados a personas.

## Dónde se usa dentro de la suite
- Bloque: Rostering (P19 a P27)
- Módulo principal: Rostering / Personal
- Usuario principal: Planificador de Rostering / Coordinador de Personal
- Antes de: Operaciones sobre Horizonte Planificado
- Después de: Scheduling

## Conceptos clave
- **Conductores Reales:** En Rostering ya no hablamos de roles abstractos, sino de empleados con DNI, contratos sindicales específicos y disponibilidad.
- **Validación Normativa:** La herramienta automatiza la validación legal y sindical para que no se asignen turnos ilegales (ej. falta de descanso).

## Flujo funcional
1. **Recibir el escenario:** Tomar el escenario consolidado desde Scheduling.
2. **Cargar la plantilla real:** Asegurar que todos los conductores y su adscripción operativa (depósito asignado) estén actualizados.
3. **Definir reglas de asignación:** Establecer límites laborales (horas de descanso, antigüedad, equidad).
4. **Cargar ausencias futuras:** Vacaciones programadas, permisos, licencias médicas preaprobadas.
5. **Ejecutar el motor de Rostering:** Lanzar el cálculo automatizado para cubrir la mayor cantidad de turnos posible sin violar restricciones legales.
6. **Revisar conflictos manuales:** Atender la cobertura faltante, conflictos de personal y reasignaciones por transferencias o cesiones temporales.
7. **Consolidar y Liberar:** Validar la solución completa y enviarla al área de Operaciones para su posterior seguimiento.

## Dependencias
Antes de usar el flujo de Rostering, debe existir:
1. Un escenario de Scheduling publicado.
2. Base de datos de empleados (Conductores) actualizada.
3. Catálogo de ausencias.

## Errores comunes
- Tratar de resolver incidencias del día actual en Rostering. El día actual se resuelve en Real Time.
- Configurar mal la adscripción de un conductor, impidiéndole tomar un servicio en su depósito.

## Cómo se usaría en una QuickStart
Guía al redactor para no hablar de "asignación manual de conductores en la calle", limitando los temas a la planeación anticipada del personal.
