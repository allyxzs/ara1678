<p align="center"><img src="assets/logo.svg" width="120" alt="ara1678 logo"></p>

# ara1678 — Cuaderno de Hidrógeno y Combustibles

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

> Cuaderno de densidad energética y emisiones de combustibles — local, private, trilingual.

## Qué hace

Cuaderno de densidad energética y emisiones de combustibles local y privado. Panel oscuro premium con héroe «fuel comparison bars», interfaz trilingüe EN/PT/ES (inglés por defecto, elección guardada), cero dependencias, solo biblioteca estándar.

- Records: **Energy (MJ/kg)** × **CO₂ (kg/kg fuel)**, with totals, average, top record and share.
- Built-in calculator: **Emissions intensity (g CO₂/MJ)** (g/MJ).
- Deterministic offline demo (fictional data, reference date 2026-12-18).

![print](assets/print.png)

![chart](assets/grafico.svg)

## Cómo ejecutarlo

```sh
make check
make demo
make serve
```

Abre http://127.0.0.1:16780 tras `make serve`. CLI: `demo`, `analyze exemplo/items.json`, `grafico [ruta]`, `serve`, `--version`, `--lang en|pt|es`.

## Ejemplo (salida real de la demo)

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

`GET /api/health`, `GET /api/demo`, `POST /api/analyze` con `{"items":[{"name":"x","value":1,"secondary":2}]}`.

## Pruebas

`make check` ejecuta todas las pruebas (incluidas las trilingües), regenera el gráfico y verifica el diff, y corre demo + analyze en el ejemplo.

## Privacidad

Funciona solo en 127.0.0.1. Sin nube, sin telemetría, sin peticiones externas; tus datos no salen de esta máquina.

## Límites honestos

Solo CO₂ de combustión: producción, transporte y fugas quedan fuera; para decidir, compara el ciclo de vida completo.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
