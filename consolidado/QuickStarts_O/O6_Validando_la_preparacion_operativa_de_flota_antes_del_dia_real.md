---
title: Validando la preparación operativa de flota antes del día real
shortTitle: Validación final de flota
intro: 'En esta guía aprenderás a realizar la auditoría final de tu inventario asignado para garantizar que no existan huecos de cobertura ni conflictos técnicos antes de que comience el día operativo.'
contentType: how-tos
versions:
  - '*'
---

## Auditoría de cobertura total por depósito

La validación final consiste en asegurar que el contador de tareas pendientes esté en cero. Un depósito operativo listo para el servicio es aquel donde cada viaje comercial tiene una matrícula física vinculada y confirmada.

Antes de empezar, asegúrate de que:
1. Has procesado todas las tareas del panel lateral de "Tareas sin asignar".
2. Has confirmado todas tus sesiones de edición (ningún bloque en el Gantt tiene borde azul).

Para validar la cobertura por depósito:
1. Entra a **Operaciones → Vista de asignación de vehículos**.
2. En la barra superior, selecciona un **Depósito** específico en los filtros globales.
3. Observa el contador global de **Tareas sin asignar**. Si el número es **0**, la cobertura para ese depósito es completa y exitosa.
4. Si el número es mayor a cero, abre el panel lateral y asigna las rutas pendientes según los procedimientos de la guía O3.

`ref: (Barra superior de la interfaz mostrando el contador de Tareas sin asignar en cero tras filtrar por un depósito operativo)`

Cuando termines esta sección, habrás garantizado que ningún servicio se quedará sin salir por falta de un vehículo físico asignado.

## Verificación de integridad y resolución de alertas

Incluso con cobertura total, pueden existir advertencias técnicas que pongan en riesgo el servicio (como un vehículo cuya autonomía no es suficiente para la ruta asignada o un solapamiento involuntario). Esta fase busca eliminar cualquier triángulo rojo de advertencia en la matriz de la flota.

Antes de empezar, asegúrate de que:
1. Has seleccionado la fecha correcta (horizonte futuro) para la auditoría.
2. No quedan tareas en el panel de Sin asignar.

Para limpiar las alertas operativas:
1. Realiza un recorrido vertical por la matriz de vehículos del depósito seleccionado.
2. Asegúrate de que no aparezca ningún **icono de advertencia** (triángulo rojo con signo de exclamación) en la columna de identidad de los vehículos.
3. Si localizas una alerta, pasa el cursor sobre ella para leer la causa raíz (ej. "Incompatibilidad técnica" o "Conflicto de horarios").
4. Procede a realizar un intercambio de vehículos o una división de tareas (Split) hasta que la alerta desaparezca.

`ref: (Matriz de vehículos limpia, sin iconos de advertencia rojos visibles en la columna de identidad)`

Cuando termines esta sección, la flota no solo estará asignada, sino que será técnicamente viable para completar el servicio sin interrupciones.

## Revisión de métricas diarias y preparación para el día real

Como paso final antes de dar por cerrada la flota, es recomendable revisar el resumen de carga de trabajo para detectar anomalías, como vehículos con un kilometraje excesivo o activos infrautilizados que podrían equilibrarse.

Antes de empezar, asegúrate de que:
1. La cobertura es total y los conflictos técnicos han sido resueltos.

Para validar las métricas de utilización:
1. Ubica la columna **Resumen diario** en la matriz de la flota (situada a la derecha del nombre del vehículo).
2. Verifica el **Total de kilómetros previstos** y el **Total de horas asignadas** para cada activo.
3. Compara estos valores; si un vehículo tiene una carga desproporcionada comparado con el resto de su modelo, considera redistribuir sus tareas.
4. Una vez validados estos indicadores, el escenario de flota está listo para ser entregado al módulo de **Real Time** para su ejecución.

`ref: (Columna Resumen Diario resaltada, mostrando los kilómetros y horas totales acumuladas por cada vehículo del depósito)`

Cuando termines esta sección, habrás realizado una preparación profesional de la flota, optimizando tanto la continuidad del servicio como el desgaste equilibrado de tus activos.

## Lecturas adicionales

- [Entendiendo Operaciones de personal y su alcance](O7_Entendiendo_Operaciones_de_personal_y_su_alcance.md)
