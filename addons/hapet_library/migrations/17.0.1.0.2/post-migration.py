"""Consolida autores-placeholder ('Sem autor' e variantes) usando o campo no_author.

Idempotente: roda na atualização para 17.0.1.0.2. Marca como 'Sem autor' os
livros cujo único autor era um placeholder e remove esses registros de autor.
"""
import logging
import unicodedata

_logger = logging.getLogger(__name__)


def _normalize(value):
    text = unicodedata.normalize('NFKD', value or '')
    text = text.encode('ascii', 'ignore').decode('ascii')
    return ''.join(text.split()).lower()


def migrate(cr, version):
    cr.execute("SELECT id, name FROM hapet_author")
    placeholder_ids = tuple(r[0] for r in cr.fetchall() if _normalize(r[1]) == 'semautor')
    if not placeholder_ids:
        _logger.info("hapet_library: nenhum autor-placeholder 'sem autor' a consolidar")
        return

    # Marca no_author=true apenas nos livros que NAO possuem outro autor real
    cr.execute("""
        UPDATE hapet_book SET no_author = true
        WHERE id IN (
            SELECT hapet_book_id FROM hapet_author_hapet_book_rel
            WHERE hapet_author_id IN %(ph)s
        )
        AND id NOT IN (
            SELECT hapet_book_id FROM hapet_author_hapet_book_rel
            WHERE hapet_author_id NOT IN %(ph)s
        )
    """, {'ph': placeholder_ids})
    marked = cr.rowcount

    # Remove os autores-placeholder; o ON DELETE CASCADE limpa os vinculos
    cr.execute("DELETE FROM hapet_author WHERE id IN %(ph)s", {'ph': placeholder_ids})

    _logger.info(
        "hapet_library: %s livro(s) marcados 'Sem autor'; %s autor(es)-placeholder removidos",
        marked, len(placeholder_ids),
    )
