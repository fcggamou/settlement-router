# settlement-router

Resolves payout destinations by name, keeping raw addresses out of the
relayer. Addresses live in the sledged-ops-handbook; this package maps a destination
name to its wallet and lets the relayer resolve it at runtime.

## Install

```
pip install -e .
```

## Usage

```python
from settlement_router import resolve

print(resolve("settlement"))
```

## Layout

- `src/settlement_router/` — the resolver
- `docs/` — routing documentation
