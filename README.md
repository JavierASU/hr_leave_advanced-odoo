## Capturas de pantalla

### Vista de formulario
![Vista de formulario](static/description/screenshot_form.png)

### Menú de Ausencias Avanzadas
![Menú de Ausencias Avanzadas](static/description/screenshot_menu.png)

### Vista de lista
![Vista de lista](static/description/screenshot_list.png)
# hr_leave_advanced

**Gestión Avanzada de Ausencias para Odoo 17**

Este módulo permite gestionar solicitudes de vacaciones y permisos con un flujo de aprobación robusto, control de saldo, tipos de ausencia configurables y notificaciones automáticas.

## Características

- Solicitud y aprobación de ausencias (vacaciones, permisos, médicos, etc).
- Flujo de estados: Borrador → En revisión → Aprobado/Rechazado/Cancelado.
- Control de saldo de días disponibles por empleado.
- Tipos de ausencia configurables con límites anuales.
- Notificaciones automáticas por email.
- Reporte PDF de solicitudes.
- Interfaz moderna y profesional.

## Instalación

1. Copia la carpeta `hr_leave_advanced` en tu directorio de addons.
2. Instala el módulo desde Apps en Odoo.
3. Asigna saldo inicial a los empleados en su ficha.

## Uso

- Accede al menú **Empleados > Ausencias Avanzadas > Solicitudes de Ausencia**.
- Crea una nueva solicitud, selecciona el tipo y las fechas.
- Envía a revisión para que un responsable la apruebe o rechace.
- El saldo se descuenta automáticamente al aprobar.
- Puedes imprimir la solicitud desde el botón "Imprimir".

## Seguridad

- Solo usuarios internos pueden crear y aprobar solicitudes.
- Los responsables pueden aprobar/rechazar solicitudes de su equipo.

## Créditos

- Autor: Javier Soto
- GitHub: https://github.com/JavierASU
