---
title: Monitorización y lectura del día operativo
shortTitle: Monitoreo en Real Time
intro: 'En esta guía aprenderás a usar la Vista de viajes en Real Time para supervisar el estado actual de los servicios, interpretar alertas tempranas y localizar tareas afectadas.'
contentType: how-tos
versions:
  - '*'
---

## Entendiendo el alcance de Real Time

Mientras que el horizonte de Operaciones te permite hacer ajustes para "mañana" o la "próxima semana", el módulo de **Real Time** está diseñado exclusivamente para gestionar el "hoy". Es la torre de control en vivo desde donde supervisas despachos, incidencias en curso y el estado exacto de cada vehículo y conductor en la calle.

`ref: (Esquema temporal: Planificación -> Operaciones (Horizonte futuro) -> Real Time (Día actual))`

Usa esta quick start para familiarizarte con el panel de monitoreo y saber leer rápidamente la salud de tu operación diaria.

Antes de empezar, asegúrate de que:
1. Las asignaciones de vehículos y personal fueron validadas en el horizonte operativo y transferidas al día real.
2. Los conductores tienen acceso a la Driver App para reportar su entrada.

Para esta quick start, usa este caso de referencia:

> **Eres el despachador en turno del Depósito Norte. Inicias tu jornada y necesitas monitorear la salida de los vehículos de la Línea L1, verificando específicamente si el conductor Juan Pérez y su autobús E-101 están en estado de salida correcta.**

Cuando termines esta sección, entenderás la diferencia crítica entre preparar la operación futura y despachar la operación actual.

## Navegando la Vista de viajes del día operativo

La herramienta principal del despachador es la **Vista de viajes**, una matriz en vivo que detalla minuto a minuto el desarrollo de cada tarea comercial y en vacío.

`ref: (Real Time -> Vista de viajes filtrada por Depósito Norte y Línea L1, mostrando la cuadrícula de viajes con estados visuales)`

Para abrir y filtrar tu monitor de control:
1. Entra a **Real Time → Vista de viajes**.
2. En la barra superior, usa el **selector de fecha** y asegúrate de que está marcado en el día de *hoy*.
3. Despliega los **Filtros avanzados** y selecciona **Depósito: Depósito Norte** y **Línea: Línea L1**.
4. Observa la cuadrícula resultante. Cada fila representa un viaje específico, mostrando su hora teórica, su hora real, y los recursos físicos asignados (Conductor y Vehículo).

Cuando termines esta sección, tendrás tu panel de control enfocado exclusivamente en la operación que te corresponde supervisar.

## Leyendo el estado operativo e interpretando alertas

Para no revisar fila por fila, GoalBus utiliza un sistema visual de estados y alertas que atrae tu atención hacia los viajes que requieren intervención.

`ref: (Detalle de una fila en la Vista de viajes mostrando un icono rojo de alerta por retraso y el estado "En curso")`

Para interpretar la salud de un viaje:
1. Revisa la columna **Estado**. Aquí verás ciclos como: *Sin asignar* (peligro de no salida), *Asignado* (listo en base), *En curso* (conduciendo) o *Finalizado* (completado con éxito).
2. Localiza la fila del viaje asignado a **Juan Pérez** con el vehículo **E-101**.
3. Si el conductor ya registró su entrada (Book-On) desde la Driver App, el estado reflejará que el recurso está confirmado.
4. Presta atención a las columnas de **Alertas y Desviaciones** (normalmente resaltadas en amarillo o rojo). Un icono rojo podría indicar que el E-101 salió de la base 5 minutos tarde, o que el viaje está sufriendo un retraso en ruta.

Cuando termines esta sección, serás capaz de detectar de un vistazo rápido qué viajes están operando con normalidad y cuáles presentan riesgos operativos inminentes.

## Lecturas adicionales

- [Resolución de incidencias en caliente (Flota y Personal)](RT2_Resolucion_de_incidencias_en_caliente.md)
