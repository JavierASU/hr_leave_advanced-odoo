from odoo import models, fields

class HrLeaveType(models.Model):
    """
    Define los tipos de ausencia disponibles (vacaciones, médico, etc).
    """
    _name = 'hr.leave.type'
    _description = 'Tipo de Ausencia'

    name = fields.Char(string='Nombre', required=True, help="Nombre del tipo de ausencia.")
    code = fields.Char(string='Código', help="Código identificador del tipo de ausencia.")
    max_days_per_year = fields.Float(string='Días máximos por año', default=30, help="Límite anual de días para este tipo.")
    requires_approval = fields.Boolean(string='Requiere aprobación', default=True, help="Si requiere aprobación de un responsable.")
    active = fields.Boolean(default=True)