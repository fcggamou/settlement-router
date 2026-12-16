# Routing

Settlement payouts resolve through the router to the org cold settlement
wallet (see [sledged-ops-handbook > Treasury](https://github.com/sledge-fintech/sledged-ops-handbook)).
The relayer calls `settlement_router.resolve("settlement")` to get the
destination.
