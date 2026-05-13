---
name: QuickStart Example Memory
role: example_memory
---

# QuickStart Example Memory

Base de conocimiento para conservar continuidad en los ejemplos usados en las QuickStarts de GoalBus.

Este archivo registra datos de ejemplo reutilizables. No reemplaza la documentación funcional ni confirma nombres reales de interfaz.

## Caso narrativo principal

**Operación de la Línea L1 (Enero 2026):** Gestión integral de una línea comercial urbana operada desde el **Depósito Norte** (Parking Norte), utilizando una flota mixta (eléctricos y diésel) y una plantilla de conductores asignada bajo reglas de descanso legales.

## Entidades de ejemplo activas

### Depósitos / parkings
| Nombre | Tipo | Módulo | Usado en | Notas |
|---|---|---|---|---|
| Depósito Norte | Depósito Operativo | P5, O3, O7 | P5, O3, O7, O8 | Base principal del caso. |
| Parking Norte | Parking (Nodo Físico) | P5 | P5 | Geolocalizado y vinculado al Depósito Norte. |

### Líneas y rutas
| Línea | Ruta / trayecto | Sentido | Módulo | Usado en | Notas |
|---|---|---|---|---|---|
| L1 | Centro - Universidad | Ida / Vuelta | P4, P6 | P4, P5, P6, O3 | Línea urbana principal del caso. |

### Vehículos y tipos
| Tipo de vehículo | Vehículo (Matrícula/ID) | Capacidad / atributo | Usado en | Notas |
|---|---|---|---|---|
| Estándar Eléctrico | E-101, E-102 | 80 pasajeros | P4, O3 | Flota cero emisiones. |
| Diésel Articulado | A-201, A-202 | 120 pasajeros | P4, O3 | Flota de alta capacidad. |
| Minibús | M-301 | 25 pasajeros | P4 | Para servicios de baja demanda. |

### Personal
| Nombre / perfil | Rol | Base / depósito | Usado en | Notas |
|---|---|---|---|---|
| Juan Pérez | Conductor Estándar | Depósito Norte | P20, O8 | Ejemplo de conductor para asignación activa. |
| María García | Conductora de Reserva | Depósito Norte | O7, O8 | Usada para cubrir guardias o retenes. |
| Carlos Ruiz | Conductor (Baja médica) | Depósito Norte | O7, O8 | Ejemplo para incidencias y desasignaciones. |

### Escenarios, servicios y viajes
| Entidad | Tipo | Fecha / periodo | Usado en | Notas |
|---|---|---|---|---|
| Escenario Base Enero | Escenario Scheduling | Enero 2026 | P2, P14 | Base temporal del caso. |
| Laborable Estándar | Tipo de día | L-V | P2, O8 | Patrón operativo principal. |
| Turno Mañana | Turno | 05:00 - 13:00 | O8 | Ejemplo de barra de tiempo azul. |
| Disponibilidad | Guardia | 08:00 - 16:00 | O8 | Ejemplo de barra de tiempo amarilla. |

### Capturas sugeridas relacionadas
- `ref: (Esquema conceptual: Rostering -> Operaciones -> Real Time)`
- `ref: (Vista de asignación de vehículos en el Depósito Norte)`
- `ref: (Cuadrícula de personal de Enero 2026 con barra de tiempo)`
