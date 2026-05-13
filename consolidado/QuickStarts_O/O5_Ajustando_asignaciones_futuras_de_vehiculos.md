---
title: Ajustando asignaciones futuras de vehículos
shortTitle: Ajustes futuros de flota
intro: 'En esta guía aprenderás a modificar la carga de trabajo de tus vehículos en el horizonte planificado mediante la desasignación, la división de tareas por autonomía y el seguimiento de la trazabilidad.'
contentType: how-tos
versions:
  - '*'
---

## Desasignando tareas para liberar activos

A veces es necesario retirar una tarea de un vehículo específico para dejarlo libre (por ejemplo, por una revisión de mantenimiento no programada) sin tener todavía un reemplazo definido. Al desasignar, la tarea se desprende del vehículo y vuelve a la bolsa de pendientes.

Antes de empezar, asegúrate de que:
1. Tienes localizado el vehículo y la tarea en el diagrama de Gantt.
2. Te encuentras en la vista operativa dentro del horizonte futuro.

Para desasignar una tarea:
1. Ve a **Operaciones → Vista de asignación de vehículos**.
2. Ubica el bloque de la ruta en el diagrama de Gantt.
3. Haz clic con el botón derecho sobre la banda superior de la tarea (o usa el menú de tres puntos).
4. Selecciona **Desasignar**.
5. La tarea desaparecerá de la línea de tiempo del vehículo y se sumará automáticamente al contador de **Tareas sin asignar**.

`ref: (Menú contextual sobre una tarea en el Gantt con la opción Desasignar resaltada)`

Cuando termines esta sección, el vehículo quedará libre de esa carga de trabajo y la tarea estará disponible en el panel lateral para ser reasignada a otro activo cuando sea conveniente.

## Dividiendo tareas por limitaciones de autonomía

Este ajuste es fundamental para la gestión de flotas eléctricas o con restricciones de combustible. Si una ruta es demasiado larga para la autonomía de un autobús disponible, puedes dividirla en dos partes para que el turno de mañana lo cubra un vehículo y el de tarde otro.

Antes de empezar, asegúrate de que:
1. Has identificado el evento o parada exacta donde se debe realizar el relevo o intercambio.

Para ejecutar la división de una tarea:
1. Haz clic con el botón derecho en la tarea asignada y selecciona **Ver detalles**.
2. Dentro del panel lateral, selecciona la acción **Dividir**.
3. El sistema mostrará la secuencia cronológica de microeventos. Selecciona el evento específico donde quieres que termine la primera parte de la ruta.
4. Confirma la acción. El sistema creará dos bloques: la parte 1 conserva el nombre original con el sufijo `_1` (asignada al vehículo actual) y la parte 2 recibe el sufijo `_2` (enviada directamente a tareas sin asignar).

`ref: (Panel de detalles de tarea mostrando la lista de eventos y el botón Dividir resaltado)`

Cuando termines esta sección, habrás fragmentado una ruta compleja en dos bloques manejables, permitiendo optimizar el uso de la flota según sus capacidades técnicas reales.

## Seguimiento de trazabilidad y retorno a planificación

Cada ajuste manual que realizas en Operaciones queda registrado y vinculado a su origen. Si detectas problemas de cobertura recurrentes, es vital identificar si el error proviene de un cálculo de planificación deficiente para solicitar un nuevo escenario.

Antes de empezar, asegúrate de que:
1. Tienes una sesión de edición activa (borde azul en el Gantt) o has consultado los metadatos de una tarea.

Para verificar la trazabilidad y escalar el problema:
1. Abre los detalles de cualquier tarea y revisa la sección de metadatos para identificar el **Escenario de origen** y el **Motor de cálculo** (ej. Classic o Algoritmo avanzado).
2. Utiliza los comandos **Deshacer / Rehacer** en la barra superior si necesitas revertir una cadena compleja de ajustes manuales antes de confirmar.
3. Si el conflicto es estructural (falta de vehículos para un tipo de día específico), utiliza esta información para reportar al área de Scheduling que el escenario publicado requiere una revisión en el Bloque P.

`ref: (Sección de metadatos de una tarea detallando el escenario de origen y el registro de auditoría)`

Cuando termines esta sección, sabrás diferenciar entre un ajuste táctico puntual y un problema de diseño que requiere retroalimentar al equipo de planificación.

## Lecturas adicionales

- [Validando la preparación operativa de flota antes del día real](O6_Validando_la_preparacion_operativa_de_flota_antes_del_dia_real.md)
