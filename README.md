<p align="center"><img src="assets/logo.svg" width="120" alt="ara1678 logo"></p>

# ara1678 — Hydrogen and Fuels Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

> Fuels energy density and emissions notebook — local, private, trilingual.

## What it does

Local-first fuels energy density and emissions notebook. Dark premium dashboard with a fuel comparison bars hero, trilingual EN/PT/ES interface (English by default, choice saved), zero dependencies, standard library only.

- Records: **Energy (MJ/kg)** × **CO₂ (kg/kg fuel)**, with totals, average, top record and share.
- Built-in calculator: **Emissions intensity (g CO₂/MJ)** (g/MJ).
- Deterministic offline demo (fictional data, reference date 2026-12-18).

![print](assets/print.png)

![chart](assets/grafico.svg)

## Quick start

```sh
make check
make demo
make serve
```

Open http://127.0.0.1:16780 after `make serve`. CLI: `demo`, `analyze exemplo/items.json`, `grafico [path]`, `serve`, `--version`, `--lang en|pt|es`.

## Example (real demo output)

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

`GET /api/health`, `GET /api/demo`, `POST /api/analyze` with `{"items":[{"name":"x","value":1,"secondary":2}]}`.

## Tests

`make check` runs the full test suite (including trilingual checks), regenerates the chart and diffs it, and runs demo + analyze on the example.

## Privacy

Runs only on 127.0.0.1. No cloud, no telemetry, no external requests; your data never leaves this machine.

## Honest limits

Combustion CO₂ only: production, transport and leakage emissions are excluded, so compare full life cycles for decisions.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
