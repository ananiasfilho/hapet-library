from odoo import models, fields

class BookCategory(models.Model):
    _name = 'hapet.book.category'
    _description = 'Categoria'
    _order = 'name asc'
    name = fields.Char('Categoria', required=True)
