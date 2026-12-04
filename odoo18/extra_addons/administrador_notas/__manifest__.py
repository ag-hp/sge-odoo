{
    'name': 'Administrador Curso',
    'version': '18.0.1.1',
    'summary': 'Este es mi primer Modulo de odoo',
    'description': """
        Es un módulo que quiere mostrar como odoo lo muestra en sus aplicaciones
    """,
    'author': 'Ariadna Garcia',
    'website': 'https://ariadna.com',
    'category': 'Uncategorized',
    'license': 'LGPL-3',
    'depends': [
        'base',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/grades_manager_menu'
        # 'views/views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}