'''Resolve payout destinations for the relayer.'''
from . import destinations

def resolve(name: str) -> str:
    try:
        return destinations.DESTINATIONS[name]
    except KeyError:
        raise ValueError(f"unknown destination: {name}")
