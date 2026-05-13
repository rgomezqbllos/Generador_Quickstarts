# Paradas (Stops)

## Propósito funcional
Definir los puntos físicos donde un vehículo puede detenerse, ya sea para servicio de pasajeros o control operativo.

## Dónde se usa dentro de la suite
- Bloque: Scheduling
- Módulo: Red Maestra

## Campos de interfaz
| Elemento | Tipo | Descripción | Impacto operativo |
|---|---|---|---|
| Nombre | Texto | Identificador público de la parada. | Visible en sistemas de pasajeros. |
| Coordenadas | Numérico | Latitud y Longitud. | Clave para cálculos de distancias y ETA. |
| ¿Es comercial? | Checkbox | Define si los pasajeros pueden subir/bajar. | Afecta los tiempos de espera. |

## Cómo se usaría en una QuickStart
Esta ficha es fuente de información para el QuickStart "P4. Preparando la red maestra con paradas, líneas y rutas".
