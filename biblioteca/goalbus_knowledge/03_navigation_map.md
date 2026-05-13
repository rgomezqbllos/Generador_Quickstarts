# Mapa de Navegación de GoalBus

## Propósito funcional
Este documento centraliza todas las rutas exactas de la interfaz de GoalBus. Actúa como la única fuente de verdad para la navegación. Si una ruta no está aquí, debe marcarse como "pendiente de confirmar" en lugar de inventarse.

## Dónde se usa dentro de la suite
- Transversal. Esencial para la redacción de pasos accionables en las QuickStarts.

## Navegación conocida

### Configuración General (Administración)
- **Gestión de usuarios:** Configuración → General → Gestión de usuarios
- **Crear Tipo de Día:** Configuración → General → Gestión de tipos de día
- **Días Festivos:** Configuración → General → Gestión de tipos de día → [Pestaña] Días festivos
- **Años Operativos:** Configuración → Años operativos
- **Configuración de Depósitos:** Pendiente de confirmar (Ruta exacta de Depósitos)
- **Unidades de Negocio:** Pendiente de confirmar

### Scheduling
- **Red Maestra:** Pendiente de confirmar
- **Tipos de Vehículo:** Configuración → Vehículos → Tipos de vehículo
- **Versiones de tiempo:** Pendiente de confirmar

### Rostering
- **Gestión de Conductores:** Configuración → Personal → Conductores
- **Crear nueva ausencia:** Configuración → Gestión de ausencias → Crear nueva ausencia
- **Tipos de Turnos:** Pendiente de confirmar

### Operaciones (Horizonte Planificado)
- **Vista de asignación de vehículos:** Operaciones → Vista de asignación de vehículos
- **Calendario de personal:** Operaciones → Calendario de personal

### Ejecución / Real Time
- **Vista de viajes del día:** Operaciones → Vista de viajes
- **Operaciones Diarias (General):** Operaciones → Operaciones Diarias

## Conceptos clave
- Las rutas deben escribirse con este formato: **Módulo principal → Sección secundaria → Vista final**.

## Campos, columnas o controles de interfaz
| Elemento | Tipo | Descripción | Impacto operativo |
|---|---|---|---|
| Menú lateral | Navegación principal | Agrupa los módulos (Configuración, Operaciones, etc.) | Permite cambiar de contexto funcional. |
| Pestañas internas | Navegación secundaria | Divide la vista principal (ej. Tipos de día vs Días festivos). | - |

## Cómo se usaría en una QuickStart
El redactor (Content Writer) o la IA debe consultar este documento *antes* de escribir los pasos "Haz clic en...". Si un paso no tiene una ruta en este mapa, se escribirá "Dirígete al módulo de [Tema] (Ruta pendiente de confirmar)".
