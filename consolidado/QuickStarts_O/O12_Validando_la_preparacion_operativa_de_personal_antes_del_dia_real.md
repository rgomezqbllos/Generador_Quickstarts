---
title: Validando la preparación operativa de personal antes del día real
shortTitle: Validación final personal
intro: 'En esta guía aprenderás a realizar el control final de la planificación de personal, verificando la recepción de tareas en la Driver App y cerrando la fase operativa antes del inicio del servicio real.'
contentType: how-tos
versions:
  - '*'
---

## Realizando la limpieza final de conflictos

Antes de entregar el horario al equipo de despacho diario (Real Time), el despachador de operaciones debe asegurarse de que no quede ningún conflicto legal o de cobertura pendiente. Un calendario con errores de cumplimiento es una vulnerabilidad que debe resolverse en esta fase de "preparación final".

Usa esta quick start para cerrar la planificación del **Depósito Norte** antes del inicio del servicio de **Enero 2026**.

Para esta quick start, usa este caso de referencia:

> **Voy a realizar la auditoría final del personal del Depósito Norte para confirmar que Juan Pérez, María García y el resto del equipo tienen sus horarios validados, cubiertos y sin conflictos pendientes.**

Para realizar la limpieza final:
1. Entra a **Operaciones → Calendario de personal**.
2. Dirige tu atención al **Contador Global de Errores** (el número en rojo en la barra superior).
3. Si el contador marca "0", tu plantilla está operativamente limpia.
4. Si aparece algún número, haz clic sobre él: el sistema filtrará la cuadrícula para mostrarte únicamente a los conductores con problemas (ej. si **Juan Pérez** aún tuviera un triángulo rojo por solapamiento).
5. Resuelve los conflictos restantes utilizando las herramientas de reasignación vistas en la guía O10 hasta que el contador llegue a cero.

`ref: (Barra superior del calendario con el contador global de errores marcando "0", indicando una solución válida)`

Cuando termines esta sección, tendrás la certeza de que el 100% de la plantilla del Depósito Norte cumple con la normativa laboral y el plan de servicio.

## Verificando la recepción de tareas (Confirmación Driver App)

Una vez que has publicado los horarios, es vital saber si los conductores han recibido y aceptado sus tareas. GoalBus integra un sistema de "recibos de lectura" que te permite saber, sin necesidad de llamadas, quién ha consultado su móvil.

Antes de empezar esta sección, asegúrate de que:
1. Has realizado la publicación definitiva de los cambios operativos.

Para auditar la recepción de tareas:
1. Observa la columna del nombre de los conductores en la cuadrícula.
2. Identifica el **indicador de alerta amarillo** con un número dinámico. Este icono aparece cuando un conductor tiene modificaciones de horario que aún no ha leído en su **Driver App**.
3. Haz clic en el icono amarillo de un conductor (ej: **Juan Pérez**) para abrir el panel de auditoría lateral.
4. Revisa los detalles: el sistema te mostrará qué cambios exactos (hora de inicio, fin o tarea) están pendientes de confirmación.
5. En el momento en que el conductor pulsa "Confirmar" en su teléfono, el icono amarillo desaparecerá instantáneamente de tu cuadrícula.

`ref: (Detalle de la cuadrícula con el indicador amarillo de notificaciones pendientes junto al nombre de Juan Pérez)`

Cuando termines esta sección, sabrás exactamente quién está informado y a quién debes contactar manualmente si se acerca la hora de inicio del turno y no hay confirmación.

## Cerrando la preparación operativa

El paso final es asegurar que el entorno de trabajo esté "limpio" de borradores. Esta congelación táctica garantiza que cuando el equipo de Real Time tome el control, lo haga sobre datos definitivos y no sobre sesiones de edición olvidadas.

Para cerrar la fase de preparación:
1. Realiza un barrido visual por la cuadrícula para confirmar que no existen **bordes azules claros** en ninguna celda. Estos bordes indican que hay cambios "en borrador" que no se han guardado permanentemente.
2. Si detectas bordes azules, haz clic en el botón **Confirmar** de la barra de herramientas superior para cerrar la sesión de edición.
3. Utiliza el filtro de **Estado: Activo** para ocultar cualquier dato histórico y visualizar la foto final del servicio de la **Línea L1**.
4. Comunica al equipo de despacho diario que la preparación operativa del **Depósito Norte** para el periodo actual está finalizada y validada.

`ref: (Vista final consolidada del calendario de personal del Depósito Norte lista para el despacho diario)`

Cuando termines esta sección, habrás finalizado con éxito la transición desde la planificación de personal hacia la ejecución real en tiempo real.

## Lecturas adicionales

- [Entendiendo la Driver App y su papel dentro de la suite](D1_Entendiendo_la_Driver_App_y_su_papel_dentro_de_la_suite.md)
- [Entendiendo el módulo Real Time y su alcance](RT1_Entendiendo_el_modulo_Real_Time_y_su_alcance.md)
