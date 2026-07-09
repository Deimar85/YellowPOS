# Decisiòn 01
Elegimos PostgreSQL en lugar de SQL Server porque es software libre, es excelente para Flask,
facilita el despliegue, tiene gran soporte.

## Decisión 02 - Autenticación de usuarios

Fecha: 12/05/2026

Se implementará un sistema de autenticación mediante selección de usuario y PIN.

El usuario seleccionará su nombre en la pantalla de inicio y posteriormente ingresará un PIN numérico.

El rol y el estado del usuario serán obtenidos desde la base de datos.

Beneficios:
- Inicio de sesión más rápido.
- Mejor experiencia en pantallas táctiles.
- No es necesario escribir el nombre del usuario.
- Facilita el control de permisos.
