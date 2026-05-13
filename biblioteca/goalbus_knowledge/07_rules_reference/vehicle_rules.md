# Reglas de Vehículos

## Propósito funcional
Definir las restricciones físicas y lógicas que gobiernan qué vehículo puede hacer qué viaje.

## Dónde se usa dentro de la suite
- Módulo: Configuración -> Vehículos
- Modos afectados: Scheduling, Operaciones de Flota

## Conceptos clave
- **Tipo de Vehículo vs Vehículo Físico:** El tipo (ej. "Autobús 12m Diésel") se usa en Scheduling. El vehículo físico (ej. "Matrícula 1234-ABC") se usa en Operaciones.
- **Compatibilidad de Ruta:** Una ruta puede restringir ciertos tipos de vehículos (ej. calles estrechas = solo microbuses).

## Estados o validaciones
- **Incompatible:** Si Operaciones intenta asignar un microbús a un servicio comercial planificado para un articulado, el sistema arroja una alerta de incompatibilidad.

## Dependencias
- Las reglas de vehículos deben estar definidas antes de que el motor de Scheduling pueda optimizar el servicio.
