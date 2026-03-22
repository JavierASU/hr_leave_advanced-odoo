from odoo import models, fields

class HrEmployee(models.Model):
    """
    Extiende el modelo de empleados para agregar jefe inmediato y saldo de días disponibles.
    """
    _inherit = 'hr.employee'

    manager_id = fields.Many2one('hr.employee', string='Jefe inmediato', help="Jefe directo del empleado.")
    leave_balance = fields.Float(string='Saldo de días disponibles', default=0, help="Días de ausencia disponibles para el empleado.")