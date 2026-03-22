{
    'name': 'Gestión Avanzada de Ausencias',
    'version': '17.0.1.0.0',
    'license': 'LGPL-3',
    'summary': 'Solicitudes de vacaciones y permisos con flujo de aprobación',
    'author': 'Javier Soto',
    'website': 'https://github.com/JavierASU',
    'category': 'Human Resources',
    'depends': ['base', 'hr', 'mail'],  # Dependencias necesarias
    'data': [
        'security/groups.xml',
        'security/ir.model.access.xml',
        'data/models.xml',
        'data/leave_types.xml',
        'data/mail_template.xml',
        'views/hr_leave_views.xml',
        'views/hr_leave_type_views.xml',
        'views/menus.xml',
        'reports/leave_report.xml',
        'reports/leave_report_template.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'installable': True,
    'application': True,
    'assets': {
        'web.assets_backend': [
            'hr_leave_advanced/static/src/css/leave_advanced_styles.css',
        ],
    },
}