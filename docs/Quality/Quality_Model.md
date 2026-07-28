# Modelo de Calidad del Software

## Modelo seleccionado

ISO/IEC 25010

## Atributos de Calidad

| Atributo | Definición | Métrica verificable | EC que lo soporta |
|-----------|------------|---------------------|-------------------|
| Funcionalidad | El sistema cumple los requisitos establecidos. | 100% de los requisitos implementados. | SRS_v1.md, app.py |
| Fiabilidad | El sistema funciona sin fallos durante su operación. | Disponibilidad ≥ 99%. | app.py |
| Usabilidad | El sistema es fácil de aprender y utilizar. | Tiempo de aprendizaje ≤ 10 minutos. | README.md |
| Rendimiento | El sistema responde de manera eficiente. | Tiempo de respuesta ≤ 2 segundos. | app.py |
| Seguridad | Protege la información contra accesos no autorizados. | 0 contraseñas almacenadas en texto plano. | config.example |
| Mantenibilidad | Facilita las modificaciones futuras. | Cobertura de pruebas ≥ 60%. | casos_prueba.md |

## Métricas clave

### Métrica 1

El sistema debe responder las consultas de inventario en un tiempo menor o igual a **2 segundos**.

### Métrica 2

Las credenciales de los usuarios deberán almacenarse utilizando **cifrado**, evitando el almacenamiento de contraseñas en texto plano.
## Control de versión

Versión: 1.0

Modelo basado en ISO/IEC 25010 para evaluar la calidad del sistema de inventario.