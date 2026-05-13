# Visión General de Módulos (Modules Overview)

## Propósito funcional
Este documento ofrece una descripción general de los módulos principales de la suite GoalBus, explicando su interconexión y qué problema resuelve cada uno.

## Módulos Principales

### 1. Configuración / Administración
- **Propósito:** Definir el ADN de la operación (Usuarios, Depósitos, Tipos de Día, Vehículos, etc.).
- **Impacto operativo:** Es la base de todo el sistema. Un error aquí (ej. un calendario mal configurado) corrompe el cálculo de todos los demás módulos.

### 2. Scheduling (Planificación)
- **Propósito:** Crear el trabajo eficiente a nivel de vehículo y servicio comercial.
- **Impacto operativo:** Define cuántos autobuses y horas teóricas se necesitan para operar la red.

### 3. Rostering (Personal)
- **Propósito:** Asignar los servicios de Scheduling a conductores reales.
- **Impacto operativo:** Garantiza que los turnos cumplan con la ley y los convenios sindicales.

### 4. Operaciones (Gestión de Horizonte)
- **Propósito:** Controlar los días o semanas venideras, asignando vehículos físicos y ajustando ausencias.
- **Impacto operativo:** Prepara la flota y la plantilla para asegurar la salida al 100% antes de que llegue el día de ejecución.

### 5. Ejecución (Real Time)
- **Propósito:** Gestionar el despacho, las incidencias, retrasos e imprevistos del día actual.
- **Impacto operativo:** Capa de respuesta inmediata para evitar "autobuses fantasma" y fallos de cobertura.

### 6. Driver App
- **Propósito:** Comunicación bidireccional entre la oficina y el conductor.
- **Impacto operativo:** Sincroniza confirmaciones de inicio, cambios de turno y reportes en tiempo real.

## Dependencias
El sistema funciona en cascada: `Configuración -> Scheduling -> Rostering -> Operaciones -> Real Time / Driver App`. Los módulos posteriores dependen de la exactitud de los anteriores.
