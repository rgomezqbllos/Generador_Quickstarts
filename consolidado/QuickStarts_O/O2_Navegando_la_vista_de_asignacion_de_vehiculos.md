---
title: Navegando la vista de asignación de vehículos
shortTitle: Vista de asignación de flota
intro: 'En esta guía aprenderás a acceder y leer el centro de control principal de tu flota, interpretando la línea de tiempo operativa para asegurar que todos los vehículos estén correctamente asignados.'
contentType: how-tos
versions:
  - '*'
---

## Entrando al centro de control de flota

La Vista de asignación de vehículos es tu diagrama de operaciones diario. En lugar de revisar listas estáticas, aquí verás una representación en tiempo real del ciclo de 24 horas de cada activo físico, permitiéndote detectar conflictos antes de que ocurran.

Para acceder a esta pantalla:
**Operaciones → Vista de asignación de vehículos**

`ref: (Captura general de la pantalla "Vista de asignación de vehículos" mostrando la matriz izquierda y el Gantt a la derecha)`

### Prerrequisitos
Antes de poder ver información útil en esta vista, asegúrate de que Scheduling haya publicado el trabajo para el horizonte temporal seleccionado y que exista un inventario de flota cargado en tu Depósito.

## Estructura de la vista: La Matriz de Flota

En el panel izquierdo de la pantalla encontrarás la **Matriz de la Flota**, la cual actúa como tu inventario permanente de activos. 

Se divide en dos bloques de información principales:

1. **Columna de Identidad:** Muestra el ID físico, el tipo de vehículo, el modelo y un icono clave para la tecnología de propulsión (diésel, eléctrico, hidrógeno).
2. **Resumen Diario:** Indica la carga de trabajo acumulada de ese autobús para el día seleccionado, detallando el total de kilómetros y las horas asignadas.

`ref: (Captura detallada del panel izquierdo enfocando las columnas de Identidad y Resumen Diario)`

## Interpretando el Diagrama de Gantt

El área de trabajo principal es la línea de tiempo horizontal. Este ciclo no empieza estrictamente a la medianoche, sino que se alinea con el inicio del día operativo configurado en la suite.

Al interpretar el gráfico, fíjate en el código de colores de los bloques, el cual define el estado de la asignación:

| Elemento Visual | Significado Operativo | Acción del sistema |
| :--- | :--- | :--- |
| **Cuadro verde sólido** | Ruta comercial | Al pasar el cursor verás la línea, la distancia y los horarios exactos. |
| **Cuadro hueco / vacío** | Viaje en vacío | Representa el movimiento del vehículo sin ingresos (pasajeros) entre ubicaciones. |
| **Banda morada** | Mantenimiento | El vehículo está bloqueado temporalmente y no puede ser asignado a rutas comerciales. |
| **Banda amarilla** | Recarga / Repostaje | Bloque de tiempo reservado exclusivamente para recuperación de energía. |
| **Banda roja** | Incidente / Accidente | El vehículo no está estructuralmente disponible para operar. |

`ref: (Captura de la línea de tiempo Gantt mostrando un recuadro verde, uno hueco y una banda morada para contrastar los colores)`

## Navegación táctica y filtros

Dado que la matriz de 24 horas contiene mucha información, cuentas con controles de navegación para no perder el foco:

- **Zoom dinámico:** Mantén presionada la tecla `Alt` y usa la rueda del ratón para ampliar o reducir la línea de tiempo con fluidez.
- **Saltos de tiempo:** Usa las flechas en la barra superior para moverte día a día, o las flechas dobles para saltar la semana completa.
- **Filtro de Superposición:** Si necesitas saber no solo qué hace el autobús, sino *quién lo conduce*, puedes activar la superposición del conductor para ver el ID de la persona en el cuadro del vehículo.

> [!TIP]
> Si te pierdes navegando por fechas futuras, simplemente haz clic en el icono **Hoy** para regresar instantáneamente a la matriz de tu día operativo actual.

## Resultado esperado

Al finalizar esta guía, debes ser capaz de localizar la vista de asignación, identificar qué vehículos están listos para operar y leer rápidamente si un bloque representa un servicio comercial, un viaje en vacío o un periodo de mantenimiento.

## Lecturas adicionales

- [Asignando vehículos a trabajo planificado](O3_Asignando_vehiculos_a_trabajo_planificado.md)
