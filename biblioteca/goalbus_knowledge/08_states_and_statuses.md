# Estados y Estatus (States and Statuses)

## Propósito funcional
Definir los diferentes estados por los que pasan las entidades dentro de GoalBus. Los colores y etiquetas de estado rigen la toma de decisiones operativas.

## Estados de Vehículos
| Estado / Validación | Significado | Qué debe hacer el usuario |
|---|---|---|
| **Disponible** | Activo y listo para ser asignado. | Puede asignarlo a cualquier tarea compatible. |
| **En Mantenimiento** | No puede circular físicamente. | Asignar un vehículo de reemplazo en Operaciones o RT. |
| **Inactivo** | Dado de baja temporal o permanentemente del sistema. | No debe usarse para planificar ni operar. |

## Estados de Viajes / Servicios (Real Time)
| Estado / Validación | Significado | Qué debe hacer el usuario |
|---|---|---|
| **Planificado** | Aún no comienza su ejecución. | Monitorear si tiene recursos asignados. |
| **En curso** | El conductor ha iniciado el viaje y está en ruta. | Seguir monitoreando en vista de mapa/Real Time. |
| **Con Retraso** | Desviación respecto al tiempo teórico. | Evaluar si requiere inyección de recursos. |
| **Incumplido / Caído** | El viaje no salió a la hora. | Justificar la caída y reportar causa. |

## Estados de Conductores (Personal)
| Estado / Validación | Significado | Qué debe hacer el usuario |
|---|---|---|
| **Presente (Fichado)** | Inició su turno en la aplicación o quiosco. | Asignarle su llave/vehículo. |
| **Ausente (No show)** | No se presentó al inicio del turno. | Disparar alarma para usar conductor de reserva. |
| **De vacaciones / Baja** | Ausencia reportada desde RRHH o app. | El sistema impide asignarle trabajo. |

## Cómo se usaría en una QuickStart
Esta referencia es vital al describir qué colores o iconos verá el despachador en la pantalla (ej. "Asegúrate de que el estado cambie a Presente").
