---
title: Entendiendo Operaciones de flota y su alcance
shortTitle: Introducción a Ops Flota
intro: 'En esta guía aprenderás dónde empieza la responsabilidad del gestor de flota dentro de GoalBus, qué procesos recibe desde planificación y cómo preparar los activos físicos antes del día operativo real.'
contentType: how-tos
versions:
  - '*'
---

## El rol operativo dentro del horizonte planificado

El área de Operaciones actúa como el puente crítico entre la teoría (lo que se planificó) y la ejecución (lo que pasa en la calle). A diferencia de Scheduling, que trabaja con "tipos de vehículo" abstractos para cuadrar viajes, las Operaciones de flota se encargan de asignar activos físicos reales (matrículas específicas) al trabajo ya liberado.

### ¿Qué recibes desde planificación?
Desde las capas de Scheduling y Rostering, el gestor de flota recibe un escenario consolidado. Este escenario contiene la necesidad teórica de flota (ej. "necesitamos 5 autobuses articulados para la Línea 1 mañana a las 6:00 AM").

### Tu responsabilidad como Gestor de Flota
Tu trabajo se enfoca en gestionar el horizonte temporal futuro (los próximos días o semanas), no el caos inmediato de *hoy* (lo cual pertenece a Real Time).

Las tareas principales incluyen:
1. **Ejecutar la asignación:** Enganchar el vehículo físico al bloque de trabajo mediante el motor de asignación automática o ajustes manuales preventivos.
2. **Revisar conflictos y cobertura:** Detectar si existen servicios sin vehículo asignado o solapamientos físicos (un mismo autobús asignado a dos rutas al mismo tiempo).
3. **Validar restricciones:** Asegurar que las reglas de vehículos se cumplen (ej. no enviar un autobús estándar a una ruta que exige un microbús por sus dimensiones).
4. **Gestionar la preparación pre-operativa:** Remplazar preventivamente autobuses que han sido marcados con el estado `En Mantenimiento`.

## Diferencia con otras capas de la suite

Para evitar solapar responsabilidades, es vital entender los límites funcionales en GoalBus:

- **Scheduling:** Construye el trabajo teórico usando recursos abstractos.
- **Rostering:** Asigna ese trabajo teórico a conductores reales (personas).
- **Operaciones de Flota (Tu módulo):** Asigna el trabajo a vehículos físicos y prepara el servicio para el horizonte futuro.
- **Real Time:** Gestiona la ejecución del día actual, resolviendo caídas de servicio de última hora.

## La interfaz principal

La herramienta principal para estas validaciones es la **Vista de Asignación de Vehículos** dentro del módulo de Operaciones. Desde allí cruzarás la demanda del servicio con el inventario físico disponible en tu Depósito asignado.

## Resultado esperado

Al dominar esta etapa operativa, asegurarás que el 100% de los servicios planificados de la próxima semana tengan un vehículo viable asignado, evitando problemas de última hora en el despacho diario.

## Lecturas adicionales

- [Navegando la vista de asignación de vehículos](O2_Navegando_la_vista_de_asignacion_de_vehiculos.md)
