#!/usr/bin/env python3
import json
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data' / 'awesome-index.json'
CATEGORIES = ROOT / 'categories'
DOCS = ROOT / 'docs'

items = json.loads(DATA.read_text(encoding='utf-8'))
by_cat = defaultdict(list)
for item in items:
    by_cat[item['category']].append(item)

slug_map = {
    'Meta / Índices': 'meta-indices',
    'Programação': 'programacao',
    'Web / Frontend': 'web-frontend',
    'Backend / APIs': 'backend-apis',
    'Infra / DevOps': 'infra-devops',
    'Segurança Ética': 'seguranca-etica',
    'IA / Dados': 'ia-dados',
    'Design / UX': 'design-ux',
    'Arte / Criatividade': 'arte-criatividade',
    'Livros / Leitura': 'livros-leitura',
    'Comics / Cultura Pop': 'comics-cultura-pop',
    'Idiomas / Educação': 'idiomas-educacao',
    'Pesquisa / Academia': 'pesquisa-academia',
    'Games': 'games',
    'Sistemas Operacionais': 'sistemas-operacionais',
    'Hardware / IoT': 'hardware-iot',
    'Produto / Negócios': 'produto-negocios',
    'Mídia / Entretenimento': 'midia-entretenimento',
    'Vida / Sociedade': 'vida-sociedade',
    'Apps / Ferramentas': 'apps-ferramentas',
}

def table(rows):
    out = ['| Nome | Tema | Idioma | Link | Descrição |', '|---|---|---:|---|---|']
    for r in sorted(rows, key=lambda x: x['name'].lower()):
        out.append(f"| {r['name']} | {r['theme']} | {r['language']} | [GitHub/Site]({r['url']}) | {r['description']} |")
    return '\n'.join(out)

# Category pages
for cat, rows in sorted(by_cat.items()):
    slug = slug_map.get(cat, cat.lower().replace(' ', '-').replace('/', '-'))
    content = f"# {cat}\n\n{table(rows)}\n\n[← Voltar ao índice](../README.md)\n"
    (CATEGORIES / f'{slug}.md').write_text(content, encoding='utf-8')

# README
cat_links = []
for cat in sorted(by_cat):
    slug = slug_map.get(cat)
    cat_links.append(f"- [{cat}](categories/{slug}.md) — {len(by_cat[cat])} listas")

featured = []
for cat in sorted(by_cat):
    slug = slug_map.get(cat)
    featured.append(f"| [{cat}](categories/{slug}.md) | {len(by_cat[cat])} | {', '.join(sorted(set(i['theme'] for i in by_cat[cat]))[:6])} |")

readme = f"""# Mega Awesome Index

Um repositório em Markdown para indexar listas **awesome** de vários gêneros, temas e áreas: tecnologia, design, livros, quadrinhos, idiomas, segurança ética, IA, games, criatividade, negócios e muito mais.

> Objetivo: ser um índice navegável para encontrar rapidamente listas curated/awesome sem depender de favoritos soltos no navegador.

## Aviso sobre segurança e cracking

Este repositório pode apontar para listas de segurança, CTF, pentest, reverse engineering e análise de malware **somente para fins éticos, educacionais, defensivos ou em laboratório autorizado**.

Não é objetivo indexar recursos de pirataria, bypass de licença, roubo de credenciais, invasão sem permissão ou malware contra terceiros.

## Como navegar

{chr(10).join(cat_links)}

## Visão geral por categoria

| Categoria | Quantidade | Temas exemplo |
|---|---:|---|
{chr(10).join(featured)}

## Índice completo

{table(items)}

## Dados estruturados

Os dados também estão em:

- [`data/awesome-index.json`](data/awesome-index.json)

Você pode editar esse arquivo e rodar:

```bash
python scripts/generate.py
```

## Como subir no GitHub

```bash
git init
git add .
git commit -m "Add mega awesome index"
git branch -M main
git remote add origin git@github.com:SEU_USUARIO/mega-awesome-index.git
git push -u origin main
```

## Licença

CC0 1.0 Universal. Use, copie e adapte livremente.
"""
(ROOT / 'README.md').write_text(readme, encoding='utf-8')

# Docs
(DOCS / 'como-contribuir.md').write_text("""# Como contribuir

1. Abra `data/awesome-index.json`.
2. Adicione um objeto com `name`, `category`, `theme`, `language`, `url` e `description`.
3. Rode `python scripts/generate.py`.
4. Faça commit das mudanças.

## Checklist

- [ ] Link público e funcional.
- [ ] Tema e categoria claros.
- [ ] Sem conteúdo de pirataria ou dano.
- [ ] Descrição curta e útil.
""", encoding='utf-8')

(DOCS / 'categorias-sugeridas.md').write_text("""# Categorias sugeridas

- Meta / Índices
- Programação
- Web / Frontend
- Backend / APIs
- Infra / DevOps
- Segurança Ética
- IA / Dados
- Design / UX
- Arte / Criatividade
- Livros / Leitura
- Comics / Cultura Pop
- Idiomas / Educação
- Pesquisa / Academia
- Games
- Sistemas Operacionais
- Hardware / IoT
- Produto / Negócios
- Mídia / Entretenimento
- Vida / Sociedade
- Apps / Ferramentas
""", encoding='utf-8')
