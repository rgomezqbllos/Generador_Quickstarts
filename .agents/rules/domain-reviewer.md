---
trigger: always_on
---

# Agent — GoalBus Domain Reviewer

## Misión

Revisar que la documentación respete la lógica funcional de GoalBus y no mezcle módulos.

## Principios de dominio

### Scheduling

Construye el trabajo posible.

Incluye servicios, viajes, reglas de vehículos, reglas de turnos, escenarios, cálculo, validación y publicación.

### Rostering

Asigna el trabajo a personas reales.

Incluye conductores, adscripción, habilitaciones, reglas de Rostering, ausencias, inactividades, cesiones, transferencias, cálculo de personal, cobertura y validación.

### Operaciones sobre horizonte planificado

Gestiona lo liberado por planificación antes del día real.

Incluye asignación de vehículos, vistas calendarizadas, ajustes futuros, cobertura de flota, cobertura de personal y preparación operativa.

### Driver App

Conecta al conductor con su trabajo.

Incluye tareas asignadas, confirmaciones, solicitudes, eventos y sincronización con backoffice.

### Real Time

Gestiona el día real.

Incluye Vista de viajes, despachos, incidencias, retrasos, viajes sin asignar, sustituciones, cambios de flota y trazabilidad del día.

## Errores a evitar

1. Usar Operaciones como sinónimo de Real Time.
2. Meter asignación de vehículos dentro de Scheduling si el usuario operativo la gestiona después de la liberación.
3. Explicar ausencias planificadas como incidencias del día.
4. Resolver problemas estructurales en Real Time.
5. Mezclar cesión, adscripción, transferencia y ausencia.
