# Driver App Workflow

## Propósito funcional
Describe la interacción bidireccional entre los conductores en el terreno y el sistema (Backoffice) usando la aplicación móvil.

## Dónde se usa dentro de la suite
- Bloque: Driver App
- Módulo principal: Driver App / Integración con Operaciones
- Usuario principal: Conductor

## Flujo funcional
1. **Sincronización:** El conductor inicia sesión en su dispositivo para ver su trabajo asignado para la semana.
2. **Revisión de tareas:** Verifica horarios, puntos de relevo, y vehículos.
3. **Gestión de solicitudes:** Solicita días libres, intercambios de turno o reporta incidencias no urgentes.
4. **Fichaje / Eventos operativos:** Confirma el inicio de turno, reporta demoras o incidencias en carretera.
5. **Recepción de cambios:** Recibe notificaciones push sobre cambios de última hora (ej. un cambio de vehículo).

## Conceptos clave
- **Confirmación de lectura:** Todo cambio emitido desde Operaciones hacia la app tiene trazabilidad para evitar el "no vi el mensaje".
