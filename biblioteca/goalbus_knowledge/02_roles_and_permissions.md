# Roles de Usuario y Permisos

## Propósito funcional
Define qué perfiles existen en GoalBus y hasta dónde llega su responsabilidad. Basado en la configuración de la "Gestión de usuarios".

## Dónde se usa dentro de la suite
- Bloque: Configuración / Administración
- Módulo: General -> Gestión de usuarios

## Conceptos clave
- **Principio del Mínimo Privilegio:** Cada usuario tiene acceso solo a lo que necesita para su trabajo.
- **Aislamiento de Datos por Depósito:** Los usuarios pueden estar vinculados a un depósito específico (ej. "Depósito Norte"), restringiendo su vista solo a los activos de ese depósito.

## Tabla Comparativa de Roles

| Rol | Función Principal | Valor Empresarial |
| :--- | :--- | :--- |
| **Administrador** | Acceso total a configuraciones, usuarios y lógica del sistema. | Control total del sistema; estricto para TI o jefe de operaciones. |
| **Gerente de Operaciones** | Edición en tiempo real, asignación de vehículos y conductores diarios. | Permite decisiones tácticas el día de la operación. |
| **Planificador General** | Visibilidad total, edita planificación pero NO puede asignar conductores. | Programa el futuro sin romper los turnos de hoy. |
| **Gestor de Vehículos** | Edita estado de vehículos (mantenimiento, asignación). | Asegura flota sin exponer datos salariales de conductores. |
| **Generador de Códigos E/S** | Cuenta de quiosco para generar códigos de acceso. | Agiliza el registro de conductores (fichaje) sin colas. |
| **Lector General** | Acceso de solo lectura a todos los módulos. | Perfecto para auditorías. |

## Errores comunes
- Dar rol de Administrador a un Planificador, arriesgando la configuración de todo el sistema operativo.
- Olvidar asignar un depósito a un gerente regional, dándole vista sobre toda la red.
