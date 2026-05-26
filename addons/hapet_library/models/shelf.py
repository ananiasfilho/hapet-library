from odoo import models, fields

class Shelf(models.Model):
    _name = 'hapet.shelf'
    _description = 'Estante'

    name = fields.Char('Nome da Estante', required=True)

