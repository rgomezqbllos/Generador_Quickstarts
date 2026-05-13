---
title: Navegando la vista calendarizada de personal
shortTitle: Vista calendarizada personal
intro: 'En esta guía aprenderás a interpretar la cuadrícula operativa de conductores, descifrando el código de colores, los estados de las tareas y el uso de filtros para gestionar la plantilla de forma eficiente.'
contentType: how-tos
versions:
  - '*'
---

## Explorando la cuadrícula de personal

La herramienta principal para la gestión táctica de conductores es la **Vista de turnos**. Esta matriz organiza a todo tu personal en filas horizontales y los días del calendario en columnas verticales, permitiéndote auditar la cobertura de toda una semana o mes de un solo vistazo.

Usa esta quick start cuando necesites localizar a un conductor específico o revisar el patrón de rotación de un grupo de trabajo.

Antes de empezar, asegúrate de que:
1. Has seleccionado el depósito o unidad de negocio que deseas revisar.
2. El calendario de personal ha sido cargado correctamente desde el módulo de planificación.

Para moverte por la cuadrícula:
1. Entra a **Operaciones → Calendario de personal**.
2. Utiliza el scroll horizontal para navegar entre fechas y el scroll vertical para buscar conductores específicos.
3. Alterna entre los dos modos de visualización disponibles en la barra superior:
   - **Vista simplificada:** Muestra solo códigos de turno y estados (ideal para auditar patrones mensuales).
   - **Vista completa:** Expande las celdas para mostrar horarios exactos y la **barra de tiempo**.

`ref: (Cuadrícula de personal mostrando el selector de modo entre Vista Simplificada y Vista Completa)`

Cuando termines esta sección, sabrás cómo localizar a cualquier conductor y cambiar el nivel de detalle de la información en pantalla según tu necesidad.

## Entendiendo el código de colores y estados

GoalBus utiliza un lenguaje visual para que puedas evaluar la validez del calendario sin necesidad de leer cada número. Cada celda utiliza colores específicos en su **barra de tiempo** (situada en el borde inferior de la celda) para indicar la actividad del conductor.

Antes de empezar, asegúrate de que:
1. Tienes activada la **Vista completa** para visualizar las barras de colores.

Para interpretar los estados visuales:
1. **Azul (Tarea activa):** El conductor tiene asignada una tarea de conducción o un viaje comercial.
2. **Amarillo (Disponibilidad):** El conductor está de guardia o en espera remunerada (retén). La barra suele cubrir la jornada completa.
3. **Blanco (Ausencia):** Indica vacaciones, bajas médicas o permisos aprobados. La celda suele mostrar el código abreviado (ej. "VAC").
4. **Sin barra (Día libre):** Indica un día de descanso oficial. No hay actividad asignada y la parte inferior de la celda aparece vacía.
5. **Celda en blanco:** Representa un estado "Sin asignar". Es una alerta que requiere acción manual para cubrir un hueco en la programación.

`ref: (Detalle de la cuadrícula con ejemplos de celdas en azul para conducción, amarillo para guardia y blanco para ausencia)`

Cuando termines esta sección, serás capaz de realizar una auditoría visual rápida para identificar quién trabaja, quién descansa y qué huecos quedan por cubrir.

## Interpretando la barra de tiempo y los turnos compuestos

La barra de tiempo es una representación gráfica de las 24 horas del día operativo. Te permite verificar visualmente la distribución de la jornada y detectar solapamientos sin abrir el detalle de la tarea.

Antes de empezar, asegúrate de que:
1. Entiendes que la barra se alinea dinámicamente con el inicio del día operativo configurado en tu sistema.

Para leer la barra de tiempo:
1. Observa la posición del segmento coloreado: un bloque a la izquierda indica un turno de mañana; un bloque a la derecha, un turno de noche.
2. Identifica los **Servicios compuestos:** Si un conductor realiza varias actividades distintas en un mismo día (ej. conduce 4 horas y luego se queda 3 horas de guardia), la barra se segmentará mostrando ambos colores (azul y amarillo) de forma secuencial.
3. Pasa el cursor sobre la celda para ver un resumen con las horas exactas de inicio, fin y el nombre de la tarea.

`ref: (Zoom a una celda de servicio compuesto con segmentos azul y amarillo diferenciados en la barra de tiempo)`

Cuando termines esta sección, podrás validar en segundos si la carga de trabajo de un conductor está bien distribuida a lo largo de su jornada.

## Uso de filtros y búsqueda avanzada

Cuando gestionas plantillas grandes, necesitas aislar rápidamente los datos relevantes. Los filtros de la cuadrícula te permiten centrarte en subconjuntos específicos de personal.

Para filtrar la información:
1. Utiliza la **barra de búsqueda** situada sobre la cuadrícula para encontrar conductores por su nombre o ID.
2. Aplica **filtros categóricos** para visualizar solo a los conductores de un **Depósito**, **Grupo de trabajo** o **Categoría laboral** específica.
3. Usa el **filtro de superposición temporal:** Introduce un rango de horas (ej. de 07:00 a 09:00) para que el sistema filtre instantáneamente y muestre solo al personal que está trabajando activamente durante ese periodo crítico.

`ref: (Barra superior de filtros destacando la búsqueda por nombre y el filtro de rango temporal)`

Cuando termines esta sección, habrás optimizado tu espacio de trabajo para gestionar únicamente al personal que requiere atención inmediata durante tu turno.

## Lecturas adicionales

- [Revisando asignaciones futuras de conductores](O9_Revisando_asignaciones_futuras_de_conductores.md)
