"""
Sizing Engine — Data Models

Defines the core data structures for apparel sizing:
- SizeSystem: Supported regional sizing standards (US, UK, EU, FR, AU, JP)
- BraSize: A specific size in a given regional standard

Core design rationale:
- US & UK share inch-based band numbers but diverge on cup letters after D
- EU, FR, AU, and JP introduce metric bands and regional offset rules
- Separating band and cup lookup indices keeps cross-system conversions traceable
"""

from enum import Enum
from dataclasses import dataclass


class SizeSystem(Enum):
    """Regional bra sizing standards.

    Phase 1: US, UK, EU (core 3)
    Phase 3: Added FR, AU, JP (expanded to 6 systems)

    Key relationships:
    - FR bands = EU bands + 15cm (e.g., EU 75 = FR 90)
    - AU uses its own numbering (6, 8, 10...) but UK cup letters
    - JP bands = EU bands (same cm), JP cups = EU cups
    """
    US = "US"
    UK = "UK"
    EU = "EU"
    FR = "FR"
    AU = "AU"
    JP = "JP"


@dataclass(frozen=True)
class BraSize:
    """Represents a specific bra size in a specific sizing system.

    Attributes:
        band: The band number (e.g., 34 for US/UK, 75 for EU)
        cup: The cup letter(s) (e.g., "B", "DD", "DDD")
        system: Which sizing system this size belongs to

    Examples:
        US 34C  → BraSize(band=34, cup="C", system=SizeSystem.US)
        EU 75B  → BraSize(band=75, cup="B", system=SizeSystem.EU)
        UK 36DD → BraSize(band=36, cup="DD", system=SizeSystem.UK)
    """
    band: int
    cup: str
    system: SizeSystem

    def __str__(self) -> str:
        return f"{self.system.value} {self.band}{self.cup}"

    def __repr__(self) -> str:
        return f"BraSize({self.system.value} {self.band}{self.cup})"
