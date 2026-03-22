from odoo import models, fields, api
from odoo.exceptions import UserError


class HrLeaveAdvanced(models.Model):
    """
    Modelo principal para la gestión avanzada de ausencias.
    Permite registrar, aprobar, rechazar y cancelar solicitudes de ausencia con flujo de aprobación y control de saldo.
    """
    _name = "hr.leave.advanced"
    _description = "Solicitud de Ausencia Avanzada"

    name = fields.Char(string="Motivo", required=True, help="Motivo o título de la ausencia.")
    date_from = fields.Date(string="Fecha inicio", required=True, help="Fecha de inicio de la ausencia.")
    date_to = fields.Date(string="Fecha fin", required=True, help="Fecha de fin de la ausencia.")
    employee_id = fields.Many2one("hr.employee", string="Empleado", required=True, help="Empleado que solicita la ausencia.")
    leave_type_id = fields.Many2one("hr.leave.type", string="Tipo de Ausencia", required=True, help="Tipo de ausencia (vacaciones, médico, etc).")
    state = fields.Selection([
        ("draft", "Borrador"),
        ("confirm", "En revisión"),
        ("approve", "Aprobado"),
        ("refuse", "Rechazado"),
        ("cancel", "Cancelado")
    ], string="Estado", default="draft", help="Estado del flujo de la solicitud.")
    days_requested = fields.Float(string="Días solicitados", compute="_compute_days_requested", store=True, help="Cantidad de días solicitados.")
    remaining_balance = fields.Float(string="Saldo restante", compute="_compute_remaining_balance", store=True, help="Saldo de días tras la solicitud.")
    notes = fields.Text(string="Notas", help="Notas adicionales sobre la ausencia.")
    color = fields.Integer(string="Color")

    def test_button(self):
        from odoo.exceptions import UserError
        raise UserError('¡El botón de prueba funciona!')

    def action_confirm(self):
        _logger = self.env['ir.logging']
        for rec in self:
            _logger.sudo().create({
                'name': 'action_confirm',
                'type': 'server',
                'level': 'INFO',
                'dbname': self.env.cr.dbname,
                'message': f"Ejecutando action_confirm para ID {rec.id} (estado actual: {rec.state})",
                'path': __name__,
                'func': 'action_confirm',
                'line': 0,
            })
            if rec.state != 'draft':
                raise UserError('Solo puedes enviar a revisión desde el estado Borrador.')
            rec.state = 'confirm'
            template = self.env.ref('hr_leave_advanced.mail_template_leave_to_approve', raise_if_not_found=False)
            if template:
                template.send_mail(rec.id, force_send=True)

    def action_approve(self):
        _logger = self.env['ir.logging']
        for rec in self:
            _logger.sudo().create({
                'name': 'action_approve',
                'type': 'server',
                'level': 'INFO',
                'dbname': self.env.cr.dbname,
                'message': f"Ejecutando action_approve para ID {rec.id} (estado actual: {rec.state})",
                'path': __name__,
                'func': 'action_approve',
                'line': 0,
            })
            if rec.state != 'confirm':
                raise UserError('Solo puedes aprobar desde el estado En revisión.')
            if rec.date_from > rec.date_to:
                raise UserError('La fecha de inicio no puede ser posterior a la fecha de fin.')
            if rec.employee_id.leave_balance < rec.days_requested:
                raise UserError('El empleado no tiene saldo suficiente.')
            rec.state = 'approve'
            rec.employee_id.leave_balance -= rec.days_requested
            template = self.env.ref('hr_leave_advanced.mail_template_leave_result', raise_if_not_found=False)
            if template:
                template.send_mail(rec.id, force_send=True)

    def action_refuse(self):
        _logger = self.env['ir.logging']
        for rec in self:
            _logger.sudo().create({
                'name': 'action_refuse',
                'type': 'server',
                'level': 'INFO',
                'dbname': self.env.cr.dbname,
                'message': f"Ejecutando action_refuse para ID {rec.id} (estado actual: {rec.state})",
                'path': __name__,
                'func': 'action_refuse',
                'line': 0,
            })
            if rec.state != 'confirm':
                raise UserError('Solo puedes rechazar desde el estado En revisión.')
            rec.state = 'refuse'
            template = self.env.ref('hr_leave_advanced.mail_template_leave_result', raise_if_not_found=False)
            if template:
                template.send_mail(rec.id, force_send=True)

    def action_cancel(self):
        _logger = self.env['ir.logging']
        for rec in self:
            _logger.sudo().create({
                'name': 'action_cancel',
                'type': 'server',
                'level': 'INFO',
                'dbname': self.env.cr.dbname,
                'message': f"Ejecutando action_cancel para ID {rec.id} (estado actual: {rec.state})",
                'path': __name__,
                'func': 'action_cancel',
                'line': 0,
            })
            if rec.state not in ['approve', 'confirm']:
                raise UserError('Solo puedes cancelar desde En revisión o Aprobado.')
            rec.state = 'cancel'

    def set_to_draft(self):
        _logger = self.env['ir.logging']
        for rec in self:
            _logger.sudo().create({
                'name': 'set_to_draft',
                'type': 'server',
                'level': 'INFO',
                'dbname': self.env.cr.dbname,
                'message': f"Ejecutando set_to_draft para ID {rec.id} (estado actual: {rec.state})",
                'path': __name__,
                'func': 'set_to_draft',
                'line': 0,
            })
            if rec.state not in ['refuse', 'cancel']:
                raise UserError('Solo puedes restablecer desde Rechazado o Cancelado.')
            rec.state = 'draft'

    @api.depends('date_from', 'date_to')
    def _compute_days_requested(self):
        for rec in self:
            if rec.date_from and rec.date_to:
                delta = (rec.date_to - rec.date_from).days + 1
                rec.days_requested = float(delta) if delta > 0 else 0.0
            else:
                rec.days_requested = 0.0

    @api.depends('employee_id.leave_balance', 'days_requested')
    def _compute_remaining_balance(self):
        for rec in self:
            if rec.employee_id and rec.days_requested:
                rec.remaining_balance = rec.employee_id.leave_balance - rec.days_requested
            else:
                rec.remaining_balance = 0.0

    def print_leave_advanced(self):
        return self.env.ref('hr_leave_advanced.action_report_leave_advanced').report_action(self)
