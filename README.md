# GoalBus QuickStarts Documentation System

Este repositorio contiene el sistema de documentación modular y el generador de **QuickStarts para la Suite GoalBus**. Está diseñado para transformar documentación técnica compleja en guías accionables para el usuario final, manteniendo una coherencia pedagógica y de dominio.

## 🚀 Objetivo del Proyecto

Centralizar y estandarizar la creación de guías rápidas (QuickStarts) que cubran todo el ciclo de vida operativo del software GoalBus, desde la planificación teórica hasta el despacho en tiempo real.

## 📁 Estructura de Módulos

La documentación está organizada siguiendo el flujo operativo natural del sistema:

### 1. Bloque P — Planificación (P1 - P27)
*   **Scheduling:** Construcción del trabajo teórico, líneas, rutas, servicios y escenarios de cálculo.
*   **Rostering:** Asignación del trabajo a personal físico, gestión de conductores, ausencias y reglas de asignación.

### 2. Bloque O — Operaciones (O1 - O12)
Gestión del horizonte planificado (antes del día real).
*   **Flota (O1-O6):** Asignación y ajuste de vehículos físicos.
*   **Personal (O7-O12):** Ajustes operativos de conductores y validación de cobertura.

### 3. Bloque D — Driver App (D1 - D3)
Interfaz del conductor para la recepción de tareas, gestión de solicitudes e incidencias.

### 4. Bloque RT — Real Time / Despacho Diario (RT1 - RT3)
Gestión del día operativo, resolución de incidencias en caliente y trazabilidad.

## 🛠️ Componentes Técnicos

*   **`.agents/`**: Reglas y flujos operativos para el equipo de redacción IA (Orquestador, Arquitecto de Información, Revisor de Dominio, etc.).
*   **`biblioteca/`**: Repositorio de conocimiento fuente (PDFs, dumps de texto, mapas de navegación).
*   **`consolidado/`**: Guías QuickStart finales listas para consumo.
*   **`scripts/`**: Herramientas de automatización como `pdf_scraper.py` para extracción de datos.
*   **`driver_names_localization.json`**: Diccionario multilingüe para mantener consistencia en los ejemplos de personal.

## 📋 Reglas de Arquitectura

1.  **Continuidad Pedagógica:** Las guías deben leerse en orden secuencial según el roadmap definido en `implementation_plan.md`.
2.  **Precisión de Interfaz:** Uso estricto de rutas de navegación y nombres de campos reales.
3.  **Memoria de Ejemplos:** Uso de entidades recurrentes (depósitos, conductores, líneas) registradas en `quickstart-example-memory.md` para facilitar el aprendizaje.

---
*Desarrollado para la mejora continua de la documentación operativa de Goal Systems.*
