# Análisis de Impacto del Cambio en el Ciclo de Desarrollo

## Proyecto

Sistema Web para la Gestión de Inventario de una Farmacia.

## Cambio propuesto

Implementación de autenticación de dos factores (2FA) para usuarios administradores con el objetivo de mejorar la seguridad del sistema.

## Impacto por fase del ciclo de desarrollo

| Fase | ¿Qué cambia? | EC afectados | Riesgo si no se controla | Evidencia de validación |
|---|---|---|---|---|
| Requisitos | Actualización de requisitos de seguridad para incluir 2FA. | SRS_v1.md | Requisitos incompletos y retrabajo. | Revisión del documento SRS. |
| Diseño | Modificación del diseño de autenticación del sistema. | Documentación técnica | Errores en la arquitectura. | Diagrama actualizado. |
| Desarrollo | Implementación del código para autenticación 2FA. | src/app.py | Fallos de seguridad. | Commit del cambio realizado. |
| Pruebas | Creación de casos de prueba para validar 2FA. | tests/casos_prueba.md | Vulnerabilidades no detectadas. | Evidencias de pruebas. |
| Despliegue | Actualización de configuración del sistema. | config/config.example | Problemas en el ambiente productivo. | Checklist de configuración. |

## Conclusión

El control de cambios mediante Gestión de Configuración de Software permite identificar los elementos afectados, registrar las modificaciones y mantener la trazabilidad durante todo el ciclo de desarrollo.

## Control de versión

Versión: 1.0

Documento utilizado para analizar el impacto de cambios durante el ciclo de desarrollo del software.