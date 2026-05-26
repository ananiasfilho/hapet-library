# Hapet Library

Módulo Odoo 17 para **gerenciamento da biblioteca da Hapet** — cadastro de livros,
autores, editoras, categorias, estantes/prateleiras, moradores e empréstimos,
com um dashboard de visão geral.

Este repositório já vem com um ambiente **Docker Compose** pronto para subir o
Odoo 17 com o módulo instalado.

![CI](https://github.com/ananiasfilho/hapet-library/actions/workflows/ci.yml/badge.svg)

---

## Sumário

- [Requisitos](#requisitos)
- [Como rodar](#como-rodar)
- [Restaurar um backup do banco](#restaurar-um-backup-do-banco)
- [Estrutura do projeto](#estrutura-do-projeto)
- [Funcionalidades do módulo](#funcionalidades-do-módulo)
- [Desenvolvimento](#desenvolvimento)
- [Migração de versão (17 → 19)](#migração-de-versão-17--19)
- [Licença](#licença)

---

## Requisitos

- [Docker](https://docs.docker.com/get-docker/) e Docker Compose v2

## Como rodar

```bash
# 1. (Opcional) configure variáveis de ambiente
cp .env.example .env

# 2. Suba os serviços
docker compose up -d

# 3. Acesse no navegador
#    http://localhost:8069
```

Na primeira vez, crie um banco pela tela inicial do Odoo (a senha mestre padrão
é `admin`, definida em `config/odoo.conf` — **altere em produção**) e instale o
app **Hapet Library** em Apps.

Para parar: `docker compose down` (os dados persistem em volumes nomeados).
Para zerar tudo, inclusive os dados: `docker compose down -v`.

### Atualizar o módulo após alterar o código

```bash
docker compose run --rm web odoo -d <SEU_BANCO> -u hapet_library --stop-after-init
docker compose restart web
```

## Restaurar um backup do banco

> O dump SQL de produção **não** faz parte deste repositório (contém dados
> pessoais). Ele é entregue separadamente.

```bash
# com os serviços no ar:
docker compose exec -T db createdb -U odoo hapet
gunzip -c hapet-full-AAAAMMDD-HHMMSS.sql.gz | docker compose exec -T db psql -U odoo -d hapet
docker compose restart web
```

## Estrutura do projeto

```
.
├── addons/
│   └── hapet_library/          # o módulo Odoo
│       ├── models/             # modelos (book, author, loan, ...)
│       ├── views/              # views XML (tree/form/search, menus, dashboard)
│       ├── security/           # regras de acesso
│       ├── migrations/         # scripts de migração de dados por versão
│       └── __manifest__.py
├── config/
│   └── odoo.conf               # configuração do Odoo
├── .github/workflows/ci.yml    # checagem de sintaxe (Python + XML + manifest)
├── docker-compose.yml
├── .env.example
└── README.md
```

## Funcionalidades do módulo

- **Livros** (`hapet.book`): nome, autores (M2M), editora, categoria, edição,
  estante/prateleira, ano de publicação, faixa etária.
- **Coluna "Autor"** na lista consolida os autores: mostra os nomes separados por
  vírgula; `Sem Autor` quando o livro é marcado como tal; ou `(não informado)`
  quando ainda não foi preenchido.
- **Checkbox "Sem autor"** (`no_author`): ao marcar, oculta o campo de autores.
  Uma _constraint_ impede marcar "Sem autor" e informar autores ao mesmo tempo.
- **Prevenção de dados ruins**: não é possível cadastrar um autor cujo nome
  normalize para "sem autor" (bloqueia variações como `Sem autor`, `SEM AUTOR`,
  `semautor`).
- **Filtros** de busca: _Sem autor_ e _Autor não informado_ (para auditoria).
- Cadastros auxiliares: autores, editoras, categorias, estantes, prateleiras,
  faixas etárias; **moradores** e **empréstimos**; e um **dashboard**.

## Desenvolvimento

O diretório `./addons` é montado em `/mnt/extra-addons` dentro do container, então
basta editar os arquivos e atualizar o módulo (veja acima). Para um shell Odoo:

```bash
docker compose run --rm web odoo shell -d <SEU_BANCO> --no-http
```

A pipeline de CI (GitHub Actions) valida sintaxe Python, XML bem-formado e o
manifest a cada push/PR.

## Migração de versão (17 → 19)

Pontos de atenção ao migrar para o Odoo 19 (use OpenUpgrade ou o serviço oficial
de upgrade da Odoo):

- `hapet.book.name_get` deve virar `_compute_display_name` / `display_name`.
- Revisar a sintaxe de atributos nas views (`invisible="no_author"` etc.).
- O script `migrations/17.0.1.0.2/post-migration.py` é idempotente e consolida
  autores-placeholder; já aplicado nos dados atuais.

## Licença

[LGPL-3](LICENSE).
