# Glosario de GoalBus

## Propósito funcional
Normalizar los términos usados en el ecosistema GoalBus. Esto evita que la IA y los redactores mezclen conceptos que suenan similares pero tienen impactos operativos drásticamente diferentes.

## Términos Centrales

### Scheduling
Construye el trabajo. Es la fase teórica donde se definen viajes, servicios y tareas basadas en la red de transporte y los tiempos estimados. No asigna el trabajo a personas reales.

### Rostering
Asigna el trabajo a personas reales. Toma la estructura creada en Scheduling y la vincula con la plantilla de conductores reales, respetando reglas laborales, convenios y disponibilidades.

### Operaciones (Horizonte Planificado)
Capa de gestión que opera sobre lo liberado por Rostering. Asigna los activos físicos (vehículos por matrícula) al trabajo planificado y prepara a la plantilla para la ejecución futura.

### Real Time (Ejecución del día)
Gestiona la ejecución del día operativo. Involucra el despacho, la atención a emergencias, el control del progreso en tiempo real y sustituciones de último minuto.

### Viaje en vacío (Deadhead)
Movimiento de vehículo sin pasajeros entre un depósito, parking, terminal, línea o punto operativo. No debe confundirse con desplazamiento de conductor.

### Desplazamiento de conductor
Movimiento de una persona (conductor) sin vehículo para llegar a un punto de inicio, relevo o finalización.

### Relevo
Cambio de conductor en ruta (usualmente en una cabecera o terminal) sin que el vehículo regrese al depósito, maximizando el uso de la flota.

### Tipo de día
Clasificación lógica (ej. "Día laborable estándar", "Domingo") que permite agrupar la programación sin hacerlo fecha por fecha.
