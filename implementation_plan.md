# MASTER ROADMAP & IMPLEMENTATION PLAN — GoalBus QuickStarts

## Objetivo
Este documento unifica el Roadmap completo de toda la suite GoalBus y el Plan de Implementación detallado para los bloques operativos (después de Planificación). Define la estructura, el orden de lectura y los objetivos de cada QuickStart a redactar.

---

## 0. Guía inicial
- **QuickStart Inicial** — Suite GoalBus, roles y módulos

---

## Bloque P — Planificación, Scheduling y Rostering
*Construye el trabajo teórico y lo asigna a la plantilla física.*

### Planificación / Scheduling
- P1. Entendiendo el rol del planificador y el flujo end-to-end
- P2. Creando la base de calendario con tipos de día y festivos
- P3. Validando el año operativo antes de planificar
- P4. Definiendo tipos de vehículo y flota permitida por línea
- P5. Preparando parkings y depósitos
- P6. Preparando la red maestra
- P7. Revisando la red operativa
- P8. Cargando viajes en vacío y desplazamientos
- P9. Definiendo versiones de tiempo y tiempos de recorrido
- P10. Creando la oferta de servicio base con viajes y horarios
- P11. Validando la estructura operativa y el estado del servicio
- P12. Definiendo reglas de vehículos para Scheduling
- P13. Definiendo tipos de turnos y reglas de turnos
- P14. Creando el primer escenario de Scheduling
- P15. Ejecutando y validando el primer cálculo de Scheduling
- P16. Publicando el escenario en fechas específicas
- P17. Creando una nueva iteración del escenario
- P18. Analizando y comparando escenarios de Scheduling

### Rostering y Operaciones Preliminares
- P19. Pasando de Scheduling a Rostering
- P20. Cargando y gestionando conductores
- P21. Gestionando la adscripción operativa del conductor
- P22. Definiendo reglas de Rostering para la asignación de personal
- P23. Gestionando ausencias, inactividades y disponibilidad de personal
- P24. Gestionando transferencias, cesiones y cambios de adscripción
- P25. Ejecutando el primer cálculo de Rostering
- P26. Revisando conflictos, cobertura y viabilidad de personal
- P27. Validando y consolidando la solución de Rostering

---

## Bloque O — Operaciones sobre horizonte planificado
*Gestiona lo liberado por planificación antes de llegar al día real.*

### O-F — Operaciones de flota
Explicar cómo el gestor revisa, asigna y ajusta vehículos físicos dentro del horizonte planificado.

- **O1. Entendiendo Operaciones de flota y su alcance**
  - Objetivo: explicar dónde empieza la responsabilidad del gestor de flota.
- **O2. Navegando la vista de asignación de vehículos**
  - Objetivo: enseñar al usuario dónde revisar las asignaciones (matriz y Gantt).
- **O3. Asignando vehículos a trabajo planificado**
  - Objetivo: explicar cómo asignar vehículos físicos a tareas planificadas.
  - *Debe cubrir:* Creación de jerarquía de flota (Tipos lógicos, Modelos y Vehículos registrados), reasignación manual y uso de sesiones de edición seguras.
- **O4. Revisando cobertura y conflictos de flota**
  - Objetivo: enseñar a identificar servicios sin vehículo, solapamientos o incompatibilidades.
- **O5. Ajustando asignaciones futuras de vehículos**
  - Objetivo: explicar cómo modificar asignaciones dentro del horizonte sin entrar a tiempo real.
- **O6. Validando la preparación operativa de flota antes del día real**
  - Objetivo: cerrar la rama de flota verificando cobertura completa por depósito y línea.

### O-P — Operaciones de personal
Explicar cómo Operaciones gestiona al personal después de Rostering y antes del día real.

- **O7. Entendiendo Operaciones de personal y su alcance**
  - Objetivo: explicar qué puede ajustar Operaciones sobre las soluciones de Rostering.
- **O8. Navegando la vista calendarizada de personal**
  - Objetivo: enseñar a leer la vista de personal por calendario y usar sus filtros.
- **O9. Revisando asignaciones futuras de conductores**
  - Objetivo: verificar que los conductores tienen trabajo asignado o ausencias futuras correctamente cargadas.
- **O10. Ajustando asignaciones futuras de personal**
  - Objetivo: hacer ajustes operativos de personal (sustituciones planificadas).
- **O11. Gestionando cobertura futura de personal dentro del horizonte**
  - Objetivo: detectar y resolver turnos sin conductor antes del día operativo.
- **O12. Validando la preparación operativa de personal antes del día real**
  - Objetivo: cerrar la rama verificando disponibilidad y preparación para sincronización con Driver App.

---

## Bloque D — Driver App
*Conecta al conductor con su trabajo asignado y con el backoffice.*

- **D1. Entendiendo y navegando la Driver App**
- **D2. Revisando y gestionando el trabajo asignado**
- **D3. Gestionando solicitudes e incidencias desde la app**

---

## Bloque RT — Real Time / Despacho diario
*Gestiona el día real (hoy), incidencias inmediatas y despachos en caliente.*

- **RT1. Monitorización y lectura del día operativo**
- **RT2. Resolución de incidencias en caliente (Flota y Personal)**
- **RT3. Trazabilidad, cierre y retroalimentación**

---

## Reglas de Arquitectura e Implementación

1. **No confundir Operaciones con Real Time:** Operaciones es preparatorio (mañana/semana próxima). Real Time es ejecución (hoy).
2. **Mantener navegación precisa:** Cada QuickStart debe usar la ruta exacta del `03_navigation_map.md`.
3. **Incluir referencias visuales:** Usar la sintaxis `ref: (descripción de captura)` después de explicar una interfaz.
4. **Formato obligatorio:** Conservar siempre frontmatter, intro, secciones funcionales, y resultado esperado. No usar sufijos de versión (`_v2`, `_final`).
