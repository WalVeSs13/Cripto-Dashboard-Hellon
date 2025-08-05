from dataclasses import dataclass

@dataclass
class Crypto:
    id: str
    name: str
    symbol: str
    current_price: float
    market_cap_rank: int
    price_change_24h: float
