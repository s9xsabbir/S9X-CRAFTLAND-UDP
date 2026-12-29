"""Settings for the sequential Craftland match run.

Fill map2 through map20 with the map codes you want to use. Empty entries
reuse map1 so the default setup can still complete a 20-match run.
"""

map1 = "#FREEFIRE88799C2E8394013AAD36CC687C46AD65K468"

# One configured Craftland map is intentionally reused for every run.
TOTAL_MATCHES = 20
MAP_CODES = (map1.strip(),) * TOTAL_MATCHES


def map_code_for_match(match_number: int) -> str:
    """Return the configured map code for a 1-based match number."""
    if not 1 <= match_number <= TOTAL_MATCHES:
        raise ValueError(f"match_number must be between 1 and {TOTAL_MATCHES}")
    return MAP_CODES[0]
