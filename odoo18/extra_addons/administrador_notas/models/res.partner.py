from odoo import models, fields

#reusamos un modulo
class ResPartner(models.Model):
    _inherit = 'res.partner'
    _order = 'email'

    is_teacher = fields.Boolean(string='Is Active', default=True)