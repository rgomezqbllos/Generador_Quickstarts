# Scheduling Workflow

## Propósito funcional
Describe el orden cronológico en el que un planificador debe construir el servicio teórico. El Scheduling es el inicio de la cadena de valor operativa en GoalBus.

## Dónde se usa dentro de la suite
- Bloque: Planificación / Scheduling
- Módulo principal: Scheduling
- Usuario principal: Planificador General
- Antes de: Rostering
- Después de: Configuración Administrativa (Tipos de día, Vehículos)

## Conceptos clave
- El planificador nunca asigna conductores reales (eso es Rostering).
- Se construyen "Bloques de trabajo" teóricos usando tipos de vehículo abstractos, no placas físicas.

## Flujo funcional
El proceso general (end-to-end) que un planificador sigue es:

1. **Definir la base de calendario:** Asegurar que los años operativos, tipos de día y festivos están correctamente cargados.
2. **Crear la red maestra:** Configurar paradas, líneas y rutas lógicas.
3. **Establecer tiempos:** Definir tiempos de recorrido dinámicos basados en la realidad (hora punta, valle).
4. **Cargar infraestructura física:** Preparar depósitos y parkings.
5. **Calcular desplazamientos lógicos:** Tiempos para viajes en vacío desde depósitos a cabeceras.
6. **Diseñar la oferta de servicio:** Añadir viajes comerciales y horarios.
7. **Aplicar reglas y restricciones teóricas:** Qué tipo de vehículo puede ir por qué ruta.
8. **Ejecutar cálculo del motor:** Utilizar el optimizador para cuadrar el servicio.
9. **Validar y Publicar:** Publicar el escenario para que esté disponible a la siguiente fase.

## Dependencias
Antes de usar el flujo de Scheduling, debe existir:
1. Una configuración base en la Administración (usuarios, depósitos activos).
2. Un calendario (Años operativos, Tipos de día).

## Errores comunes
- Intentar programar vehículos individuales o conductores con nombres concretos en esta fase.
- Olvidar marcar un día como Festivo, lo que causa la ejecución errónea del día normal.

## Cómo se usaría en una QuickStart
Este contenido rige la secuencia de los QuickStarts del bloque P (P1 a P18). La IA debe consultar este flujo para entender qué enseñar primero y qué enseñar después.
