from odoo import models, fields

class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    manager_id = fields.Many2one('hr.employee', string='Jefe inmediato')
    leave_balance = fields.Float(string='Saldo de días disponibles', default=0)