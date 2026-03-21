from odoo import models, fields

class HrLeaveType(models.Model):
    _name = 'hr.leave.type'
    _description = 'Tipo de Ausencia'

    name = fields.Char(string='Nombre', required=True)
    code = fields.Char(string='Código')
    max_days_per_year = fields.Float(string='Días máximos por año', default=30)
    requires_approval = fields.Boolean(string='Requiere aprobación', default=True)
    active = fields.Boolean(default=True)