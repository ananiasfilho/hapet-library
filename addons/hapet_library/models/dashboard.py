from odoo import models, fields, api
from datetime import date

class LibraryDashboard(models.TransientModel):
    _name = 'hapet.library.dashboard'
    _description = 'Painel da Biblioteca'

    total_books = fields.Integer('Total de Livros', compute='_compute_stats')
    top_books_ids = fields.Many2many('hapet.book', compute='_compute_stats', string='Top Livros')
    late_loans_ids = fields.Many2many('hapet.loan', compute='_compute_stats', string='Livros em Atraso')
    today_loans_ids = fields.Many2many('hapet.loan', compute='_compute_stats', string='Devoluções Hoje')
    top_residents_ids = fields.Many2many('hapet.resident', compute='_compute_stats', string='Top Locadores')

    @api.depends()
    def _compute_stats(self):
        for rec in self:
            rec.total_books = self.env['hapet.book'].search_count([])
            # Top 10 mais locados
            loan_data = self.env['hapet.loan'].read_group(
                [('book_id', '!=', False)],
                ['book_id', 'book_id_count'],
                ['book_id'],
                orderby='book_id_count desc', limit=10
            )
            top_books = [data['book_id'][0] for data in loan_data if data['book_id']]
            rec.top_books_ids = [(6, 0, top_books)]

            # Livros atrasados
            late_loans = self.env['hapet.loan'].search([
                ('date_due', '<', fields.Date.today()),
                ('date_return', '=', False),
            ])
            rec.late_loans_ids = [(6, 0, late_loans.ids)]

            # Devoluções hoje
            today_loans = self.env['hapet.loan'].search([
                ('date_due', '=', fields.Date.today()),
                ('date_return', '=', False),
            ])
            rec.today_loans_ids = [(6, 0, today_loans.ids)]

            # Top 10 locadores
            resident_data = self.env['hapet.loan'].read_group(
                [('resident_id', '!=', False)],
                ['resident_id', 'resident_id_count'],
                ['resident_id'],
                orderby='resident_id_count desc', limit=10
            )
            top_residents = [data['resident_id'][0] for data in resident_data if data['resident_id']]
            rec.top_residents_ids = [(6, 0, top_residents)]
