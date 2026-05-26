from odoo import models, fields
import uuid

class Resident(models.Model):
    _name = 'hapet.resident'
    _description = 'Morador'

    code = fields.Char('Código', default=lambda self: str(uuid.uuid4())[:8], readonly=True, copy=False)
    name = fields.Char('Nome Completo', required=True)
    cpf = fields.Char('CPF')
    birth_date = fields.Date('Data de Nascimento')
    note = fields.Text('Observação')
