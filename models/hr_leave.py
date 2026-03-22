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
    days_requested = fields.Float(string="Días solicitados", compute="_compute_days_requested", store=True)
    remaining_balance = fields.Float(string="Saldo restante", compute="_compute_remaining_balance", store=True)

    # Botones de estado
    def action_confirm(self):
        for rec in self:
            if rec.state != 'draft':
                continue
            rec.state = 'confirm'
            # Notificación a manager
            template = self.env.ref('hr_leave_advanced.mail_template_leave_to_approve', raise_if_not_found=False)
            if template:
                template.send_mail(rec.id, force_send=True)

    def action_approve(self):
        for rec in self:
            if rec.state != 'confirm':
                continue
            if rec.date_from > rec.date_to:
                raise ValueError('La fecha de inicio no puede ser posterior a la fecha de fin.')
            if rec.employee_id.leave_balance < rec.days_requested:
                raise ValueError('El empleado no tiene saldo suficiente.')
            rec.state = 'approve'
            # Notificación a empleado
            template = self.env.ref('hr_leave_advanced.mail_template_leave_result', raise_if_not_found=False)
            if template:
                template.send_mail(rec.id, force_send=True)

    def action_refuse(self):
        for rec in self:
            if rec.state not in ['confirm']:
                continue
            rec.state = 'refuse'
            # Notificación a empleado
            template = self.env.ref('hr_leave_advanced.mail_template_leave_result', raise_if_not_found=False)
            if template:
                template.send_mail(rec.id, force_send=True)

    def set_to_draft(self):
        for rec in self:
            if rec.state == 'refuse':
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
