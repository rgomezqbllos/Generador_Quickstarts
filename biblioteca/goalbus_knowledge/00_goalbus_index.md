# Índice General de GoalBus

## Propósito funcional
Este documento actúa como el mapa mental principal de la suite GoalBus. Define los grandes bloques de la plataforma y explica cómo está estructurada esta base de conocimiento para que cualquier redactor de QuickStarts o IA sepa dónde buscar la información correcta antes de escribir.

## Dónde se usa dentro de la suite
- Bloque: Transversal (Toda la suite)
- Módulo: Todos
- Usuario principal: Administradores, Planificadores, Gestores de Operaciones

## Estructura de la Base de Conocimiento
Esta base de conocimiento está dividida de forma modular para evitar mezclar reglas de negocio con navegación de interfaz:

1. **Glosario (`04_glossary.md`):** Normaliza los términos para hablar con precisión.
2. **Mapa de Navegación (`03_navigation_map.md`):** Rutas exactas en la interfaz. No inventar botones que no estén allí.
3. **Flujos Funcionales (`05_workflows/`):** Explican el orden cronológico de las acciones (ej. Scheduling -> Rostering -> Operaciones -> Real Time).
4. **Fichas de Entidades (`09_quickstart_source_cards/`):** Explicación detallada de campos y estados para paradas, líneas, tipos de vehículo, etc.

## Bloques Principales de GoalBus
1. **Administración / Configuración:** Establece las reglas, depósitos, años operativos y seguridad.
2. **Scheduling (Planificación):** Construye la red teórica, servicios y tareas sin personas físicas.
3. **Rostering:** Asigna el trabajo creado en Scheduling a conductores reales.
4. **Operaciones sobre Horizonte Planificado:** Toma lo liberado por Rostering y gestiona flota y personal antes del día real.
5. **Real Time (Ejecución):** Gestión del día en curso, incidencias y despachos.

## Dependencias
Para entender Operaciones, es obligatorio entender la diferencia entre Scheduling y Rostering.

## Cómo se usaría en una QuickStart
Este índice no se traduce directamente en una QuickStart, sino que se utiliza como **contexto maestro** por el agente redactor para no mezclar conceptos (por ejemplo, hablar de "asignación de conductores" en un QuickStart de Scheduling).
