'''Named payout destinations.

The canonical wallet for each name is recorded in the sledged-ops-handbook
(single source of truth); this module maps names to wallets.
'''

# "org cold settlement wallet" is recorded in sledged-ops-handbook > Treasury.
DESTINATIONS = {
    "settlement": "org cold settlement wallet",
    "hot-relayer": "relayer hot wallet",
}
