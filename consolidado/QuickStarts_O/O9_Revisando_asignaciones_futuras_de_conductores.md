---
title: Revisando asignaciones futuras de conductores
shortTitle: Revisión asignación personal
intro: 'En esta guía aprenderás a identificar y diagnosticar problemas en el calendario de personal, localizando huecos sin asignar y resolviendo conflictos de cumplimiento legal antes del día operativo.'
contentType: how-tos
versions:
  - '*'
---

## Identificando huecos de cobertura (Celdas en blanco)

La primera prioridad de un despachador es garantizar que no existan "servicios huérfanos". En la cuadrícula de personal, un servicio sin asignar se representa como una celda completamente vacía, lo que indica que el motor de planificación o una edición manual han dejado un turno sin conductor.

Usa esta quick start cuando recibas una solución de Rostering y necesites validar la preparación del **Depósito Norte** para la operación de **Enero 2026**.

Para esta quick start, usa este caso de referencia:

> **Voy a revisar el calendario de Juan Pérez y otros conductores del Depósito Norte para detectar turnos sin cubrir en la línea L1 durante la primera semana de enero.**

Para localizar huecos de cobertura:
1. Entra a **Operaciones → Calendario de personal**.
2. Utiliza el filtro de **Depósito** y selecciona **Depósito Norte**.
3. Escanea la cuadrícula buscando celdas sin barra de tiempo (celdas blancas).
4. Si encuentras una celda en blanco en un día laborable, haz clic en ella para ver los detalles de la tarea de la **Línea L1** que ha quedado descubierta.

`ref: (Cuadrícula de personal con una celda en blanco resaltada indicando falta de conductor para un servicio de la Línea L1)`

Cuando termines esta sección, sabrás distinguir visualmente entre un día libre (sin barra) y una brecha crítica de cobertura (celda blanca).

## Diagnosticando errores de cumplimiento (Triángulos rojos)

GoalBus valida en tiempo real que cada asignación cumpla con la normativa laboral y el convenio colectivo. Si una asignación infringe una regla (como el tiempo de descanso mínimo entre turnos), el sistema marcará la celda con un indicador visual de advertencia.

Antes de empezar esta sección, asegúrate de que:
1. Has localizado conductores con indicadores de advertencia en la cuadrícula.

Para diagnosticar un error de cumplimiento:
1. Localiza el **triángulo rojo con signo de exclamación** directamente dentro de la celda problemática.
2. Observa el número junto al triángulo; indica cuántas reglas distintas se están infringiendo en ese día (ej. un "2" significa que hay dos infracciones simultáneas).
3. Pasa el cursor sobre el triángulo rojo para abrir el **tooltip de diagnóstico**.
4. Lee la descripción en lenguaje natural (ej: "El turno asignado supera el máximo diario de 9 horas de conducción").

`ref: (Detalle de la celda de Juan Pérez con un triángulo rojo y el tooltip de diagnóstico explicando la infracción de horas)`

Cuando termines esta sección, habrás identificado no solo dónde hay un fallo, sino la causa técnica exacta que lo genera.

## Filtrando por el contador global de errores

En depósitos con cientos de conductores, buscar triángulos rojos manualmente es ineficiente. El sistema centraliza todos los fallos en un contador global que permite "limpiar" la vista para centrarte solo en los casos que requieren atención inmediata.

Antes de empezar esta sección, asegúrate de que:
1. Estás visualizando el periodo correcto en la cuadrícula.

Para usar el filtro masivo de errores:
1. Localiza el **Contador de errores** (número en color rojo) en la barra superior de la pantalla.
2. Haz clic directamente sobre el número del contador.
3. Observa cómo la cuadrícula se filtra automáticamente: el sistema oculta a los conductores que cumplen el plan y deja visibles solo a aquellos con conflictos pendientes de resolver.
4. Selecciona a un conductor de la lista filtrada (como **Juan Pérez**) para comenzar su corrección.

`ref: (Barra superior con el contador global de errores resaltado y la cuadrícula mostrando solo conductores con conflictos)`

Cuando termines esta sección, habrás optimizado tu tiempo de gestión enfocándote únicamente en el personal con problemas de viabilidad.

## Revisando infracciones acumulativas y semanales

Existen reglas que no se rompen en un solo día, sino por la acumulación de trabajo a lo largo de un periodo (ej: "un conductor no puede trabajar más de seis días consecutivos"). Estos errores afectan al perfil del conductor y se muestran de forma independiente a las celdas diarias.

Para auditar errores acumulativos:
1. Dirígete a la **columna del conductor** (en el extremo izquierdo, junto al nombre).
2. Busca el recuento de errores acumulativos que aparece junto a la identidad del conductor.
3. Haz clic en ese recuento para abrir el panel de **Infracciones de rango**.
4. Valida si el conflicto se debe a una infracción de descanso semanal o a un exceso de horas acumuladas en el periodo de **Enero 2026**.

`ref: (Columna izquierda de conductores mostrando el recuento acumulado de errores junto al nombre del conductor)`

Cuando termines esta sección, tendrás una visión completa de la viabilidad del calendario, tanto a nivel de tareas diarias como de cumplimiento laboral semanal.

## Lecturas adicionales

- [Ajustando asignaciones futuras de personal](O10_Ajustando_asignaciones_futuras_de_personal.md)
