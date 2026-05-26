from odoo import models, fields

class AgeGroup(models.Model):
    _name = 'hapet.age.group'
    _description = 'Faixa Etária'

    name = fields.Char('Nome da Faixa Etária', invisible=True)

