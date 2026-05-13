---
title: Ajustando asignaciones futuras de personal
shortTitle: Ajustes personal operativo
intro: 'En esta guía aprenderás a resolver conflictos y huecos de cobertura en el calendario de personal, utilizando herramientas de reasignación quirúrgica y gestionando las solicitudes de los conductores.'
contentType: how-tos
versions:
  - '*'
---

## Cubriendo huecos mediante la reasignación manual

Cuando detectas una celda blanca (sin asignar), tu tarea es encontrar a un conductor disponible y cualificado para cubrir ese servicio. Esta acción es la base de la estabilidad operativa y asegura que ningún viaje de la línea quede desatendido.

Usa esta quick start cuando necesites cubrir un turno de la **Línea L1** que ha quedado vacío en el **Depósito Norte**.

Para esta quick start, usa este caso de referencia:

> **Voy a reasignar un turno matutino de la Línea L1 (que Juan Pérez no puede realizar por exceso de horas) a la conductora de reserva María García.**

Para asignar un conductor manualmente:
1. Localiza la celda vacía (en blanco) en la cuadrícula de **Operaciones → Calendario de personal**.
2. Haz clic derecho sobre la celda vacía y selecciona **Asignar**.
3. El sistema abrirá una lista de conductores candidatos filtrados automáticamente por:
   - **Habilitación:** Solo conductores autorizados para el Depósito Norte.
   - **Disponibilidad:** Solo personal que no tenga solapamientos de horario en ese día.
   - **Cumplimiento:** El sistema prioriza a quienes no generen infracciones de descanso al aceptar la nueva tarea.
4. Selecciona a **María García** de la lista y confirma la acción.

`ref: (Ventana de asignación manual mostrando la lista de conductores candidatos filtrados por viabilidad técnica y legal)`

Cuando termines esta sección, verás que la celda de María García ahora muestra la barra azul de tarea activa y el hueco de la línea L1 ha desaparecido de la lista de pendientes.

## Gestionando ausencias e intercambios de turnos

El calendario operativo es dinámico y debe absorber las solicitudes que los conductores envían desde su aplicación móvil. Estas peticiones aparecen directamente en tu cuadrícula como iconos interactivos en las esquinas de las celdas.

Antes de empezar esta sección, asegúrate de que:
1. Identificas los iconos visuales: **Reloj** (Solicitud de ausencia) y **Flechas dobles** (Intercambio de turno).

Para procesar una solicitud:
1. Haz clic en el **icono del reloj** en la celda de un conductor (ej. **Carlos Ruiz**, que ha reportado una indisponibilidad para el día de mañana).
2. Revisa los detalles en el panel lateral: tipo de ausencia, fechas y motivo.
3. Haz clic en **Aprobar**. El sistema desasignará automáticamente cualquier tarea que Carlos tuviera ese día, marcándola como "Sin asignar" para que busques un sustituto.
4. Para **Intercambios**, haz clic en las flechas dobles y valida la comparación de ambos turnos. El sistema te avisará si el intercambio genera algún conflicto de fatiga antes de permitirte confirmar.

`ref: (Panel lateral de revisión de solicitudes con los detalles de la ausencia de Carlos Ruiz y el botón de aprobación)`

Cuando termines esta sección, habrás integrado las incidencias de personal en el plan de servicio sin perder la trazabilidad de por qué cambió el calendario.

## Uso de la asignación masiva específica (Bisturí operativo)

Si un conductor se ausenta por varios días o renuncia repentinamente, reasignar turno por turno es ineficiente. Puedes usar la herramienta de "Asignación masiva" para extraer quirúrgicamente el horario de un escenario ya publicado y asignarlo a un nuevo recurso.

Para ejecutar una reasignación masiva:
1. Haz clic en el **nombre del conductor de destino** en la columna izquierda (el conductor que recibirá el trabajo).
2. Selecciona **Asignación masiva** en el menú desplegable.
3. En el modal, define el intervalo de fechas y selecciona el **Escenario Base Enero** como origen de los datos.
4. Selecciona al "conductor de origen" (el que tenía el plan original en el escenario) y ejecuta la importación.
5. El sistema borrará cualquier tarea previa del conductor de destino y le inyectará el nuevo bloque de trabajo.

`ref: (Configuración del modal de Asignación masiva para importar quirúrgicamente un rango de fechas de un escenario)`

Cuando termines esta sección, habrás rellenado un bloque de varios días de trabajo para un conductor en un solo paso, ahorrando tiempo y garantizando la coherencia con el plan maestro.

## Confirmando la sesión de edición y notificando cambios

Todos los ajustes manuales aparecen con un **borde azul claro** en la cuadrícula. Esto indica que estás trabajando en una "sesión de edición" (borrador) y que los conductores aún no han sido notificados.

Para finalizar y publicar tus ajustes:
1. Revisa visualmente que no queden triángulos rojos de error tras tus modificaciones.
2. Haz clic en el botón **Confirmar** (o Publicar) en la barra de herramientas superior.
3. El sistema guardará los cambios permanentemente y enviará una notificación automática a la **Driver App** de los conductores afectados (como María García), solicitando su confirmación de lectura.

`ref: (Barra superior con el botón de Confirmar resaltado y la cuadrícula volviendo al estado sólido tras la publicación)`

Cuando termines esta sección, habrás cerrado el ciclo de ajuste operativo y el personal tendrá su horario actualizado y listo para la ejecución real del servicio.

## Lecturas adicionales

- [Gestionando cobertura futura de personal dentro del horizonte](O11_Gestionando_cobertura_futura_de_personal_dentro_del_horizonte.md)
