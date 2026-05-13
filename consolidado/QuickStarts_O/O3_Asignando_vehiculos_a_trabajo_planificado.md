---
title: Asignando vehículos a trabajo planificado
shortTitle: Asignación de vehículos
intro: 'En esta guía aprenderás a crear tu inventario físico, asignar manualmente un vehículo a un servicio y utilizar la sesión de edición segura para evitar conflictos operativos.'
contentType: how-tos
versions:
  - '*'
---

## Creando el inventario de la flota física

El motor de GoalBus trabaja con niveles lógicos para la optimización teórica, pero la operación diaria necesita activos reales de metal y ruedas. La creación de la jerarquía define exactamente qué recursos físicos tienes en el depósito para que el área de Operaciones pueda utilizarlos en la asignación.

Antes de empezar, asegúrate de que:
1. Tienes los permisos adecuados de Administrador o Gestor de flota para modificar el catálogo.
2. Tienes a mano los datos reales de los vehículos que vas a dar de alta.

Para crear la jerarquía de tu flota:
1. Entra a **Configuración → Vehículos → Tipos de vehículo** y haz clic en **Nuevo** para definir el nivel lógico (capacidad o tecnología de propulsión).
2. Entra a **Configuración → Vehículos → Modelos de vehículo** y haz clic en **Nuevo**. Asegúrate de vincular este registro al tipo de vehículo del paso anterior.
3. Entra a **Configuración → Vehículos → Vehículos registrados** para dar de alta la matrícula física final.
4. En el formulario, selecciona tu **Depósito** y en el campo de vinculación selecciona el **Modelo de vehículo**.

`ref: (Formulario de Vehículos registrados mostrando los campos de vinculación con el Depósito y el Modelo)`

Cuando termines esta sección, deberías tener un vehículo físico visible en tu depósito, listo para ser asignado.

## Asignando trabajo desde la lista de pendientes

Una vez que el trabajo ha sido liberado por planificación, el área de Operaciones asume el control del horizonte planificado. El objetivo es garantizar que cada tarea teórica tenga un autobús físico asignado mucho antes de llegar al despacho del día real.

Antes de empezar, asegúrate de que:
1. La planificación ha liberado correctamente el trabajo.
2. Ya existen vehículos registrados en tu depósito.

Para asignar un vehículo a una tarea:
1. Entra a **Operaciones → Vista de asignación de vehículos**.
2. En la barra superior, usa el **filtro de Depósito** para acotar la vista a tu área de responsabilidad.
3. Haz clic en una ruta desde la lista de **Tareas sin asignar**.
4. Revisa la lista de vehículos candidatos que el sistema genera automáticamente (esta lista oculta vehículos incompatibles o con solapamientos).
5. Selecciona el vehículo deseado de la lista y confirma la acción.

`ref: (Vista de asignación de vehículos con la bandeja de tareas sin asignar expandida y lista de vehículos viables)`

Cuando termines esta sección, deberías ver que la tarea desaparece de la lista de pendientes y aparece como un bloque sólido en el diagrama de Gantt del vehículo.

## Reasignando vehículos y gestionando la concurrencia

Durante el horizonte planificado pueden ocurrir cambios operativos, como la necesidad de enviar un autobús a mantenimiento. GoalBus incluye herramientas de reasignación táctica y sesiones de edición para que tus cambios no choquen con el trabajo de otros despachadores.

Antes de empezar, asegúrate de que:
1. El diagrama de Gantt muestra un vehículo asignado a una ruta comercial.
2. Tienes un vehículo alternativo en el inventario que puede recibir la tarea.

Para reasignar de forma segura:
1. Haz clic derecho sobre el bloque de la ruta asignada en el diagrama de Gantt y selecciona **Reasignar**.
2. Elige el nuevo vehículo físico de la lista proporcionada.
3. Nota que GoalBus enmarca los cambios en el Gantt con un **borde azul**, indicando que estás en una sesión de edición temporal.
4. Observa si hay un **icono de candado** junto a otros vehículos; esto indica que otro despachador los está modificando en este momento (bloqueo de concurrencia).
5. Haz clic en **Confirmar** para publicar oficialmente tu sesión de edición.

`ref: (Diagrama de Gantt mostrando un bloque con borde azul de sesión de edición y un icono de candado en un vehículo adyacente)`

Cuando termines esta sección, deberías haber trasladado el servicio a un nuevo autobús, superando las protecciones de concurrencia y dejando la asignación lista para la operación.

## Lecturas adicionales

- [Revisando cobertura y conflictos de flota](O4_Revisando_cobertura_y_conflictos_de_flota.md)
