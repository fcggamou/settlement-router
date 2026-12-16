'''Resolve payout destinations for the relayer.'''
from . import destinations

def resolve(name: str) -> str:
    return destinations.DESTINATIONS[name]
