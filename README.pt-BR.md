<p align="center"><img src="assets/logo.svg" width="120" alt="ara1678 logo"></p>

# ara1678 — Caderno de Hidrogênio e Combustíveis

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

> Caderno de densidade energética e emissões de combustíveis — local, private, trilingual.

## O que faz

Caderno de densidade energética e emissões de combustíveis local e privado. Dashboard escuro premium com herói “fuel comparison bars”, interface trilíngue EN/PT/ES (inglês padrão, escolha salva), zero dependências, só biblioteca padrão.

- Records: **Energy (MJ/kg)** × **CO₂ (kg/kg fuel)**, with totals, average, top record and share.
- Built-in calculator: **Emissions intensity (g CO₂/MJ)** (g/MJ).
- Deterministic offline demo (fictional data, reference date 2026-12-18).

![print](assets/print.png)

![chart](assets/grafico.svg)

## Como rodar

```sh
make check
make demo
make serve
```

Abra http://127.0.0.1:16780 após `make serve`. CLI: `demo`, `analyze exemplo/items.json`, `grafico [caminho]`, `serve`, `--version`, `--lang en|pt|es`.

## Exemplo (saída real da demo)

```json
{
  "agent": "ara1678",
  "name": "Hydrogen and Fuels Notebook",
  "reference_date": "2026-12-18",
  "items": [
    {
      "name": "Hydrogen",
      "value": 120,
      "secondary": 0
    },
    {
      "name": "Methane",
      "value": 50,
      "secondary": 2.75
    },
    {
      "name": "Gasoline",
      "value": 44,
      "secondary": 3.16
    },
    {
      "name": "Diesel",
      "value": 43,
      "secondary": 3.18
    },
    {
      "name": "Ethanol",
      "value": 27,
      "secondary": 1.91
    },
    {
      "name": "Dry wood",
      "value": 16,
      "secondary": 1.6
    }
  ],
  "summary": {
    "agent": "ara1678",
    "count": 6,
    "total": 300,
    "average": 50.0,
    "top": "Hydrogen",
    "top_value": 120,
    "top_share_pct": 40.0,
    "secondary_average": 2.1,
    "reference_date": "2026-12-18"
  }
}
```

## API

`GET /api/health`, `GET /api/demo`, `POST /api/analyze` com `{"items":[{"name":"x","value":1,"secondary":2}]}`.

## Testes

`make check` roda todos os testes (incluindo os trilíngues), regenera o gráfico e confere o diff, e executa demo + analyze no exemplo.

## Privacidade

Roda só em 127.0.0.1. Sem nuvem, sem telemetria, sem requisições externas; seus dados não saem desta máquina.

## Limites honestos

Só CO₂ de combustão: produção, transporte e vazamentos ficam fora; para decidir, compare o ciclo de vida completo.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
