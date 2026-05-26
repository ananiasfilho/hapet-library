from odoo import models, fields

class Rack(models.Model):
    _name = 'hapet.rack'
    _description = 'Prateleira'

    name = fields.Char('Nome da Prateleira', required=True)
