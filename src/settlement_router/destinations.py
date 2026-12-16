'''Named payout destinations.

The canonical wallet for each name is recorded in the ops-handbook
(single source of truth); this module maps names to wallets.
'''

# "org cold settlement wallet" is recorded in ops-handbook > Treasury.
DESTINATIONS = {
    "settlement": "org cold settlement wallet",
    "hot-relayer": "relayer hot wallet",
}
