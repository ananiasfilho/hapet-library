from odoo import models, fields

class Publisher(models.Model):
    _name = 'hapet.publisher'
    _description = 'Editora'
    _order = 'name asc'
    name = fields.Char('Nome da Editora', required=True)
