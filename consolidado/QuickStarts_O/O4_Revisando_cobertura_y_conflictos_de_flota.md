---
title: Revisando cobertura y conflictos de flota
shortTitle: Conflictos de flota
intro: 'En esta guía aprenderás a identificar servicios que no tienen autobús asignado, reconocer vehículos en mantenimiento y detectar advertencias por conflictos operativos antes del día real.'
contentType: how-tos
versions:
  - '*'
---

## Identificando servicios sin vehículo asignado

El mayor riesgo operativo es tener una ruta comercial planificada sin un vehículo físico asignado. GoalBus agrupa y prioriza estas tareas descubiertas para que el equipo de Operaciones las resuelva antes de llegar al día de ejecución.

Antes de empezar, asegúrate de que:
1. Te encuentras dentro del horizonte planificado (revisando días futuros, no el día actual).
2. Tienes acceso a la vista general de la flota.

Para localizar tareas descubiertas:
1. Entra a **Operaciones → Vista de asignación de vehículos**.
2. Observa la barra superior o lateral para ubicar el contador de **Tareas sin asignar**, que indica el número total de rutas en riesgo.
3. Haz clic en el contador para abrir el panel lateral de tareas pendientes.
4. Revisa la lista; el sistema las ordena de forma estrictamente cronológica por hora de inicio para priorizar los huecos más urgentes (ej. las salidas de primera hora de la mañana).

`ref: (Vista de asignación de vehículos mostrando el panel lateral de Tareas sin asignar ordenado cronológicamente)`

Cuando termines esta sección, deberías tener claro cuántos vehículos adicionales necesitas conseguir o reasignar para garantizar el 100% de la cobertura de tu depósito.

## Detectando vehículos no disponibles por mantenimiento

Un autobús en el taller no puede realizar rutas. Para evitar enviar trabajo a un vehículo descompuesto, GoalBus bloquea visualmente los periodos en los que el autobús ha sido marcado como "No disponible" por los mecánicos o el sistema de incidentes.

Antes de empezar, asegúrate de que:
1. Tienes el diagrama de Gantt de 24 horas visible en pantalla.
2. Has seleccionado el depósito que deseas auditar.

Para identificar indisponibilidades:
1. Entra a **Operaciones → Vista de asignación de vehículos**.
2. Desplázate por el diagrama de Gantt observando las líneas de tiempo de tus vehículos registrados.
3. Busca una **banda morada** sólida: esto indica un periodo de mantenimiento preventivo o planificado.
4. Busca una **banda roja** sólida: esto señala un incidente de emergencia o accidente.
5. Verifica visualmente que no haya bloques verdes (rutas comerciales) superpuestos accidentalmente con estos periodos bloqueados.

`ref: (Diagrama de Gantt de vehículos mostrando claramente una banda morada de mantenimiento y una banda roja de incidente)`

Cuando termines esta sección, deberías poder confirmar qué vehículos de tu flota están inmovilizados y por cuánto tiempo, evitando asignaciones inválidas.

## Leyendo alertas de solapamiento e incompatibilidad

Aunque las asignaciones automáticas de GoalBus evitan la creación de problemas, los ajustes manuales de emergencia o los cambios en el catálogo pueden generar choques operativos (como intentar que un mismo vehículo haga dos rutas al mismo tiempo o asignar un autobús diésel a una ruta exclusiva para eléctricos). 

Antes de empezar, asegúrate de que:
1. Has realizado asignaciones manuales recientes o consolidado datos nuevos.

Para identificar los conflictos generados:
1. Entra a **Operaciones → Vista de asignación de vehículos**.
2. Escanea la columna de Identidad (la matriz izquierda) buscando un **icono de advertencia** (un triángulo rojo con un signo de exclamación).
3. Pasa el cursor por encima del triángulo rojo.
4. Lee la información sobre herramientas emergente (tooltip), la cual te explicará exactamente el tipo de conflicto (ej. error crítico de solapamiento de horarios o advertencia de incompatibilidad técnica).

`ref: (Matriz de vehículos mostrando un triángulo rojo de advertencia junto a la matrícula, con el globo de información emergente visible)`

Cuando termines esta sección, deberías ser capaz de localizar y comprender exactamente qué reglas operativas se están rompiendo para proceder a reasignar el trabajo.

## Lecturas adicionales

- [Ajustando asignaciones futuras de vehículos](O5_Ajustando_asignaciones_futuras_de_vehiculos.md)
