from odoo import models, fields, api

class HrLeaveAdvanced(models.Model):
    _name = "hr.leave.advanced"
    _description = "Solicitud de Ausencia Avanzada"

    name = fields.Char(string="Motivo", required=True)
    date_from = fields.Date(string="Fecha inicio", required=True)
    date_to = fields.Date(string="Fecha fin", required=True)
    employee_id = fields.Many2one("hr.employee", string="Empleado", required=True)
    state = fields.Selection([
        ("draft", "Borrador"),
        ("confirm", "Confirmado"),
        ("approve", "Aprobado"),
        ("refuse", "Rechazado")
    ], string="Estado", default="draft")
