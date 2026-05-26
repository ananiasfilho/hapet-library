from odoo import models, fields, api

class Loan(models.Model):
    _name = 'hapet.loan'
    _description = 'Locação de Livro'

    book_id = fields.Many2one('hapet.book', string='Livro', required=True)
    resident_id = fields.Many2one('hapet.resident', string='Morador', required=True)
    date_loan = fields.Date('Data de Retirada', default=fields.Date.context_today, required=True)
    date_due = fields.Date('Data Prevista de Devolução', required=True)
    date_return = fields.Date('Data de Devolução Real')
    note = fields.Text('Observação')
    state = fields.Selection([
        ('open', 'Em aberto'),
        ('returned', 'Devolvido'),
        ('late', 'Atrasado')
    ], string='Status', compute='_compute_state', store=True)

    @api.depends('date_due', 'date_return')
    def _compute_state(self):
        for loan in self:
            if loan.date_return:
                loan.state = 'returned'
            elif loan.date_due and fields.Date.context_today(self) > loan.date_due:
                loan.state = 'late'
            else:
                loan.state = 'open'
