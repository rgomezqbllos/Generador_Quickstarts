---
title: Gestionando cobertura futura de personal dentro del horizonte
shortTitle: Gestión cobertura personal
intro: 'En esta guía aprenderás a auditar la cobertura de personal para periodos críticos, asegurando que todos los servicios y tareas auxiliares tengan los recursos necesarios antes del día operativo.'
contentType: how-tos
versions:
  - '*'
---

## Auditando la cobertura en horas punta

Para garantizar la continuidad del servicio, no basta con que los conductores tengan trabajo; el despachador debe verificar que en los momentos de mayor demanda (hora punta) la cantidad de personal desplegado sea la correcta. GoalBus permite realizar esta auditoría mediante filtros de superposición temporal que aislan la actividad de un rango horario específico.

Usa esta quick start cuando necesites validar que el **Depósito Norte** tiene suficiente personal para cubrir la salida de la mañana de la **Línea L1** en **Enero 2026**.

Para esta quick start, usa este caso de referencia:

> **Voy a verificar la cobertura de conductores en el Depósito Norte entre las 07:00 y las 09:00 para asegurar el inicio del servicio de la Línea L1 durante la hora punta.**

Para auditar la cobertura temporal:
1. Entra a **Operaciones → Calendario de personal**.
2. En la barra de filtros superior, localiza y utiliza el **Filtro de Superposición Temporal**.
3. Define el intervalo de búsqueda: de **07:00** a **09:00**.
4. Filtra por el **Depósito Norte**.
5. Observa cómo la cuadrícula se reduce para mostrar exclusivamente a los conductores que tienen tareas activas que se solapan con ese intervalo.
6. Si detectas que el número de barras azules es inferior al número de autobuses que deben salir para la **Línea L1**, habrás identificado una brecha de cobertura que requiere una asignación urgente.

`ref: (Filtro de superposición temporal configurado en la cuadrícula para mostrar solo el personal activo en el pico de la mañana)`

Cuando termines esta sección, habrás aislado los datos críticos para una toma de decisiones rápida sin perderte en la inmensidad del calendario mensual.

## Detectando y resolviendo lagunas en tareas auxiliares

La operación no solo depende de los viajes comerciales. Las tareas de guardia (standby), formación o apoyo en depósito son esenciales para absorber incidencias. Si una de estas tareas "no relacionadas con la conducción" queda vacía, la operativa puede verse comprometida ante cualquier imprevisto.

Antes de empezar esta sección, asegúrate de que:
1. Tienes visibilidad sobre el panel de **Tareas auxiliares** o no relacionadas con la conducción.

Para resolver una laguna de cobertura auxiliar:
1. Revisa el panel de tareas y busca servicios como "Guardia de Depósito" marcados como **Sin asignar**.
2. Si falta una tarea necesaria para cubrir el servicio de **Enero 2026**, haz clic en el botón **Crear tarea**.
3. En el cuadro de diálogo, selecciona el **Tipo de tarea** (ej. Guardia) y el **Depósito Norte**.
4. Puedes usar la función de "Número de tareas por día" para generar múltiples posiciones de guardia idénticas en un solo paso.
5. Una vez creadas, utiliza las herramientas de asignación (vistas en O10) para vincular estas guardias a conductores disponibles.

`ref: (Formulario de creación de múltiples tareas de guardia para reforzar la reserva de conductores en el Depósito Norte)`

Cuando termines esta sección, habrás asegurado que los servicios de apoyo están tan cubiertos y validados como los viajes de pasajeros.

## Balanceando la carga de trabajo entre conductores

Una cobertura eficiente implica que el trabajo esté distribuido de forma equilibrada. Si unos conductores están saturados (generando triángulos de error por fatiga) y otros tienen exceso de disponibilidad, el despachador debe balancear la carga para evitar riesgos operativos.

Para balancear la cobertura:
1. Utiliza los filtros categóricos para ver solo un **Grupo de trabajo** específico del **Depósito Norte**.
2. Compara visualmente la densidad de las barras de tiempo azules entre compañeros.
3. Si un conductor como **Juan Pérez** presenta una carga excesiva que genera conflictos legales, utiliza el menú contextual para desasignar una de sus tareas.
4. Busca a un conductor con menor carga o que se encuentre en estado de **Disponibilidad** (barra amarilla) y reasígnale la tarea liberada.

`ref: (Vista comparativa de la cuadrícula que permite identificar desequilibrios en la asignación de horas de trabajo)`

Cuando termines esta sección, no solo tendrás el 100% de los servicios cubiertos, sino que lo habrás logrado optimizando el uso del personal y respetando los límites de salud laboral.

## Lecturas adicionales

- [Validando la preparación operativa de personal antes del día real](O12_Validando_la_preparacion_operativa_de_personal_antes_del_dia_real.md)
