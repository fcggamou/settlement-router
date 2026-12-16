import pytest

def test_resolve_settlement():
    from settlement_router import resolve
    assert resolve("settlement") == "org cold settlement wallet"

def test_unknown_raises():
    from settlement_router import resolve
    with pytest.raises(ValueError):
        resolve("nope")
