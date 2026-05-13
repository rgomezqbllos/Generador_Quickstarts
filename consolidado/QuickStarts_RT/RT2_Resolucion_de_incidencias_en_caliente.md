---
title: Resolución de incidencias en caliente (Flota y Personal)
shortTitle: Resolución en caliente
intro: 'En esta guía aprenderás a reaccionar ante contingencias del día real, gestionando ausencias imprevistas, cambios de vehículo de última hora y viajes sin asignar.'
contentType: how-tos
versions:
  - '*'
---

## Priorizando y gestionando viajes sin asignar

El riesgo más crítico en Real Time es un viaje comercial a punto de salir que no tiene un recurso físico asociado (conductor o vehículo). Esta situación debe ser la máxima prioridad del despachador.

`ref: (Real Time -> Vista de viajes filtrada por Estado: Sin asignar, mostrando un servicio de la Línea L1 en rojo)`

Usa esta quick start para resolver interrupciones inmediatas en la operación y asegurar la continuidad del servicio.

Antes de empezar, asegúrate de que:
1. Tienes abierta la **Vista de viajes** en el módulo de **Real Time**.
2. Estás visualizando la operación del día de *hoy*.

Para esta quick start, usa este caso de referencia:

> **Durante el turno de mañana en el Depósito Norte, la conductora María García sufre una indisposición repentina y no puede presentarse. Su servicio en la Línea L1 queda descubierto a pocos minutos de salir, y necesitas sustituirla por un conductor de guardia.**

Para asignar un recurso a un viaje descubierto:
1. En **Real Time → Vista de viajes**, usa los **Filtros avanzados** y selecciona **Estado: Sin asignar**.
2. Localiza el viaje afectado de la Línea L1 que dejó la conductora ausente.
3. Haz clic derecho sobre el viaje o abre su detalle, y selecciona la opción de **Asignar conductor**.
4. El sistema mostrará una lista del personal de guardia disponible en ese momento en el **Depósito Norte**. Selecciona un conductor sustituto y confirma.
5. El viaje cambiará su estado a *Asignado*, y el nuevo conductor recibirá la actualización inmediata en su Driver App.

Cuando termines esta sección, habrás salvado un viaje de ser cancelado cubriendo la vacante en tiempo récord.

## Sustituyendo vehículos por incidencias mecánicas

Si un autobús sufre una avería antes de salir o en ruta, debes realizar un cambio de flota en caliente sin alterar la planificación original del servicio.

`ref: (Formulario de cambio de vehículo en Real Time, mostrando la sustitución del averiado E-101 por el articulado A-201)`

Antes de empezar esta sección, asegúrate de que:
1. El taller o el conductor ha confirmado que el vehículo no puede continuar operando.

Para realizar un cambio de flota inmediato:
1. Localiza el viaje afectado en la **Vista de viajes** (ej. el servicio que estaba realizando **Juan Pérez** con el vehículo **E-101**).
2. Abre el detalle de la asignación y selecciona la acción de **Cambiar vehículo** o **Reemplazar activo**.
3. Selecciona el nuevo vehículo disponible en la base (ej. el **A-201**).
4. El sistema verificará que el A-201 es compatible con la Línea L1 y ejecutará el reemplazo. El E-101 quedará liberado para que el taller registre su avería.

Cuando termines esta sección, la operación continuará con un nuevo autobús, manteniendo el registro histórico de que ambos vehículos participaron en el servicio.

## Gestionando ausencias no planificadas del conductor

A diferencia de las vacaciones planificadas (que se gestionan en Operaciones de horizonte), una indisposición de última hora se resuelve directamente en Real Time.

`ref: (Formulario de incidencia de personal en Real Time registrando la ausencia imprevista de María García)`

Para registrar una ausencia en el día real:
1. Ve al panel de control de recursos en **Real Time**.
2. Busca el perfil de **María García** y selecciona **Registrar incidencia** o **Añadir ausencia**.
3. Selecciona un motivo justificado (ej. Enfermedad).
4. El sistema desasignará automáticamente a la conductora de todos los viajes restantes del día, marcándolos como "Sin asignar" para que el despachador los cubra progresivamente.

Cuando termines esta sección, el cuadrante diario reflejará la realidad de los recursos disponibles, y el sistema de nóminas tomará nota de la incidencia en caliente.

## Lecturas adicionales

- [Trazabilidad, cierre y retroalimentación](RT3_Trazabilidad_cierre_y_retroalimentacion.md)
