# -*- coding: utf-8 -*-
# from odoo import http


# class HrLeaveAdvanced(http.Controller):
#     @http.route('/hr_leave_advanced/hr_leave_advanced', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/hr_leave_advanced/hr_leave_advanced/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('hr_leave_advanced.listing', {
#             'root': '/hr_leave_advanced/hr_leave_advanced',
#             'objects': http.request.env['hr_leave_advanced.hr_leave_advanced'].search([]),
#         })

#     @http.route('/hr_leave_advanced/hr_leave_advanced/objects/<model("hr_leave_advanced.hr_leave_advanced"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('hr_leave_advanced.object', {
#             'object': obj
#         })

