---
title: Entendiendo Operaciones de personal y su alcance
shortTitle: Alcance personal operativo
intro: 'En esta guía aprenderás el papel crítico de Operaciones en la gestión de conductores, diferenciando entre la planificación maestra de Rostering y los ajustes tácticos necesarios antes del día real.'
contentType: how-tos
versions:
  - '*'
---

## El papel de Operaciones en la gestión de personal

Mientras que Rostering se encarga de crear el rompecabezas de turnos y descansos a largo plazo, el área de Operaciones es la dueña del "horizonte cercano". Su misión es recibir el trabajo planificado y garantizar que siga siendo viable a medida que nos acercamos al día de ejecución, gestionando las variaciones que ocurren días antes del despacho real.

Usa esta quick start cuando necesites entender los límites de tu responsabilidad al gestionar personal en el módulo de Operaciones.

Antes de empezar, asegúrate de que:
1. El bloque de Rostering (Bloque P) ha finalizado y publicado una solución válida.
2. Entiendes que en este módulo no reconstruyes el calendario completo, sino que realizas parches operativos para proteger la salida del servicio.

`ref: (Esquema conceptual: Rostering (Planificación) -> Operaciones de personal (Horizonte cercano) -> Real Time (Ejecución))`

Cuando termines esta sección, comprenderás que Operaciones actúa como el guardián final de la viabilidad del personal.

## La transición de Rostering a Operaciones

Una vez que el calendario de personal es liberado por planificación, el equipo operativo asume el control. En esta fase, los conductores ya tienen asignados sus servicios, pero pueden surgir imprevistos (como una baja médica reportada con 48 horas de antelación) que Rostering no pudo prever durante el cálculo masivo.

Para entender esta transición, considera estos puntos:
1. **Rostering (Semanas/Meses antes):** Define quién trabaja qué día, respetando convenios y optimizando recursos.
2. **Operaciones (Días/Horas antes):** Recibe esa "foto fija" y la ajusta según la realidad cambiante (ausencias de última hora, cesiones o cambios en las habilitaciones).
3. **Responsabilidad:** Si el problema afecta a un solo día o conductor, es Operativo. Si el problema afecta a la estructura de descansos de todo el mes, debe volver a Rostering.

Cuando termines esta sección, sabrás que tu trabajo en Operaciones comienza exactamente donde termina el de planificación.

## El alcance de los ajustes operativos

Operaciones de personal tiene herramientas específicas para modificar el calendario sin romper las reglas de negocio. Estas acciones son de naturaleza táctica y se ejecutan directamente sobre la vista calendarizada.

Las acciones principales en Operaciones de personal son:
1. **Asignación y Reasignación:** Vincular a un conductor de reserva a un turno que ha quedado descubierto.
2. **Desasignación:** Liberar a un conductor de su tarea debido a una incidencia reportada antes del día real.
3. **Gestión de la cobertura:** Validar visualmente que el 100% de los servicios de los próximos días tienen un conductor asignado con licencia válida y descanso suficiente.

`ref: (Vista de Operaciones de personal con herramientas de reasignación y validación de cobertura resaltadas)`

Cuando termines esta sección, conocerás el "kit de herramientas" disponible para mantener la operatividad del personal.

## Diferencia entre ajuste operativo y rediseño de asignación

Es fundamental saber cuándo detenerse. Realizar cambios masivos manualmente en el calendario operativo puede provocar errores en cascada que afecten la fatiga o los descansos legales de los conductores.

Reglas para decidir el camino:
1. **Ajuste operativo:** Se soluciona con un cambio puntual (ej. cubrir una ausencia de mañana con un retén). Se realiza en **Operaciones → Calendario de personal**.
2. **Rediseño:** Requiere volver a ejecutar el motor de optimización de Rostering porque las ausencias son masivas o hay cambios estructurales en la oferta de conductores. Debe escalar al **Bloque P**.

Para confirmar que el ajuste es operativo y seguro:
1. Verifica que el cambio no genera una alerta roja de "Incumplimiento de descanso".
2. Asegúrate de que el conductor asignado tiene la habilitación técnica necesaria para la línea.

Cuando termines esta sección, sabrás identificar si una incidencia se resuelve con un ajuste rápido o si requiere una nueva iteración de planificación maestra.

## Lecturas adicionales

- [Navegando la vista calendarizada de personal](O8_Navegando_la_vista_calendarizada_de_personal.md)
