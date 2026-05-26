from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Book(models.Model):
    _name = 'hapet.book'
    _description = 'Livro da Biblioteca Hapet'

    name = fields.Char('Nome do Livro', required=True)
    no_author = fields.Boolean('Sem autor', default=False)
    author_ids = fields.Many2many('hapet.author', string='Autores')
    author_display = fields.Char(
        string='Autor',
        compute='_compute_author_display',
    )
    publisher_id = fields.Many2one('hapet.publisher', string='Editora')
    edition = fields.Selection(
        [('1', '1'), ('2', '2'), ('3', '3'), ('4', '4'), ('5', '5'),
         ('6', '6'), ('7', '7'), ('8', '8'), ('9', '9'), ('10', '10'), ('11_plus', '11 ou mais')],
        string='Edição'
    )
    shelf_id = fields.Many2one('hapet.shelf', string='Estante')
    rack_id = fields.Many2one('hapet.rack', string='Prateleira')
    publication_year = fields.Char('Ano da Publicação (YYYY)', size=4)
    age_group_id = fields.Many2one('hapet.age.group', string='Faixa Etária')
    category_id = fields.Many2one('hapet.book.category', string='Categoria')

    @api.depends('author_ids', 'author_ids.name', 'no_author')
    def _compute_author_display(self):
        for rec in self:
            if rec.no_author:
                rec.author_display = 'Sem Autor'
            elif rec.author_ids:
                rec.author_display = ', '.join(rec.author_ids.mapped('name'))
            else:
                rec.author_display = '(não informado)'

    @api.onchange('no_author')
    def _onchange_no_author(self):
        """Ao marcar 'Sem autor', limpa os autores selecionados na interface."""
        if self.no_author:
            self.author_ids = [(5, 0, 0)]

    @api.constrains('no_author', 'author_ids')
    def _check_no_author_consistency(self):
        for rec in self:
            if rec.no_author and rec.author_ids:
                raise ValidationError(
                    'Não é possível marcar "Sem autor" e, ao mesmo tempo, informar autores. '
                    'Desmarque "Sem autor" ou remova os autores.'
                )

    @api.constrains('publication_year')
    def _check_publication_year(self):
        for rec in self:
            if rec.publication_year and (not rec.publication_year.isdigit() or len(rec.publication_year) != 4):
                raise ValidationError('O Ano da Publicação deve ter exatamente 4 dígitos numéricos (ex: 2025).')
                
    def name_get(self):
        result = []
        for book in self:
            author = book.author_ids[:1].mapped('name')
            parts = [book.name]
            if author:
                parts.append(author[0])
            if book.publication_year:
                parts.append(str(book.publication_year))
            result.append((book.id, " - ".join(parts)))
        return result
