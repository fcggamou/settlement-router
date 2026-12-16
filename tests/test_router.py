def test_resolve_settlement():
    from settlement_router import resolve
    assert resolve("settlement") == "org cold settlement wallet"
