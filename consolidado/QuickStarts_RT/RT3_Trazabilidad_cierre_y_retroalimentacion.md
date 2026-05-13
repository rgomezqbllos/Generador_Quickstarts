---
title: Trazabilidad, cierre y retroalimentación
shortTitle: Cierre y trazabilidad
intro: 'En esta guía aprenderás a auditar los cambios realizados durante el día, cerrar la jornada operativa y generar información de retroalimentación para mejorar la planificación futura.'
contentType: how-tos
versions:
  - '*'
---

## Asegurando la trazabilidad de los cambios operativos

Cada sustitución en caliente, retraso o avería registrada en Real Time genera una huella de auditoría. Es vital que el despachador verifique que la realidad de la calle coincide con los datos del sistema antes de cerrar el día, garantizando que el pago de nóminas y los reportes de calidad sean exactos.

`ref: (Panel de trazabilidad o histórico del día mostrando los cambios manuales aplicados a los viajes de la Línea L1)`

Usa esta quick start para consolidar la información del día y finalizar tu turno de despacho asegurando la integridad de los datos.

Antes de empezar, asegúrate de que:
1. El día operativo está llegando a su fin y la mayoría de los vehículos han retornado al depósito.
2. Has resuelto todas las alertas rojas en la **Vista de viajes**.

Para esta quick start, usa este caso de referencia:

> **El día operativo en el Depósito Norte ha concluido. El despachador necesita auditar que el cambio de vehículo de Juan Pérez (del E-101 al A-201) y la ausencia de María García quedaron correctamente registrados antes de cerrar el día y enviar los datos.**

Para revisar el histórico del día:
1. Entra a **Real Time → Vista de viajes** y filtra por los servicios finalizados de la **Línea L1**.
2. Selecciona viajes que sufrieron contingencias (como el de Juan Pérez) y abre la pestaña de **Historial** o **Trazabilidad**.
3. Verifica que el sistema detalla la hora exacta del cambio de vehículo y qué usuario del sistema (despachador) autorizó la modificación.
4. Asegúrate de que no queden viajes marcados como *En curso* si físicamente los autobuses ya están estacionados en la base.

Cuando termines esta sección, tendrás certeza de que el sistema refleja con exactitud cronológica lo que realmente sucedió en la calle.

## Cerrando el día operativo

El "cierre del día" es el acto formal en el que Real Time bloquea las ediciones manuales para una fecha concreta, consolidando los datos y enviándolos a los módulos de exportación (nóminas, mantenimiento de flota y reportes al cliente/autoridad).

`ref: (Pantalla de cierre de operaciones mostrando el checklist de validación antes de confirmar el bloqueo del día)`

Antes de empezar esta sección, asegúrate de que:
1. Ningún viaje del Depósito Norte se encuentra *Sin asignar* o *En curso* en el día que deseas cerrar.

Para ejecutar el cierre diario:
1. Dirígete a la sección de **Cierre Operativo** o **Consolidación** dentro de Real Time (la ubicación exacta dependerá de tus permisos de usuario).
2. Selecciona la fecha de hoy. El sistema ejecutará una pre-validación automática para buscar inconsistencias (ej. un conductor con horas superpuestas).
3. Si el sistema arroja advertencias, resuélvelas directamente en la Vista de viajes.
4. Una vez que la validación esté limpia, pulsa el botón **Cerrar día** o **Consolidar**. 

Cuando termines esta sección, la fecha quedará en estado de solo lectura, impidiendo alteraciones posteriores no autorizadas.

## Retroalimentando la Planificación

El ciclo de GoalBus es continuo. Si en Real Time notas que los viajes de la Línea L1 sufren retrasos sistemáticos todos los días a las 08:00 AM, el despachador debe proveer esta información al planificador para que ajuste los tiempos de recorrido en el próximo escenario.

Para asegurar la mejora continua:
1. Extrae un reporte de desviaciones de la semana desde el módulo de informes.
2. Identifica cuellos de botella reales frente a los tiempos teóricos.
3. Envía esta evidencia al equipo de Scheduling para que utilicen versiones de tiempo más holgadas en la próxima publicación (tal como se explica en P9).

Cuando termines esta sección, el esfuerzo operativo del día servirá para optimizar los futuros cálculos y reducir las incidencias en caliente.

## Lecturas adicionales

- Has completado el ciclo end-to-end. Puedes revisar cualquier fase de la suite volviendo a la [Guía inicial](../QuickStart_Inicial_Suite_GoalBus_roles_y_modulos.md)
