import unicodedata

from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Author(models.Model):
    _name = 'hapet.author'
    _description = 'Autor'
    _order = 'name asc'
    name = fields.Char('Nome do Autor', required=True)

    @staticmethod
    def _normalize(value):
        """Minúsculas, sem acentos e sem espaços, para comparar nomes."""
        text = unicodedata.normalize('NFKD', value or '')
        text = text.encode('ascii', 'ignore').decode('ascii')
        return ''.join(text.split()).lower()

    @api.constrains('name')
    def _check_name_not_placeholder(self):
        for rec in self:
            if self._normalize(rec.name) == 'semautor':
                raise ValidationError(
                    'Não cadastre um autor chamado "Sem autor". '
                    'Para indicar que o livro não possui autor, use a opção '
                    '"Sem autor" no cadastro do livro.'
                )
