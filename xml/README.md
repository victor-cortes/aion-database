# Arquivos XML necessários

Coloque os arquivos de dados do cliente Aion nesta pasta. Eles **não** são versionados no Git por serem muito grandes.

## Arquivos obrigatórios

| Arquivo | Uso |
|---------|-----|
| `Items.xml` | Definições de itens |
| `npcs.xml` | Definições de NPCs/monstros e drops comuns |
| `CommonDropItems.xml` | Itens associados a cada common drop |
| `client_strings_item.xml` | Nomes/descrições de itens (i18n) |
| `client_strings_item2.xml` | Nomes/descrições de itens — parte 2 (i18n) |
| `client_strings_monster.xml` | Nomes i18n — catálogo de NPCs (parte 1) |
| `client_strings_npc.xml` | Nomes i18n — catálogo de NPCs (parte 2) |

## Como obter

Extraia ou exporte esses XMLs dos arquivos do cliente Aion (pasta `data` / ferramentas de unpack do servidor).

## Gerar SQL

Com todos os arquivos acima nesta pasta, execute na raiz do projeto:

```bash
python main.py
```

Os scripts SQL serão gerados em `sql/` (`00-item.sql`, `01-monster.sql`, etc.).
