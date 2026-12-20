class Currency:
    """A currency which is used in a country. Two currencies are equal if their ISO 4217 codes are equal."""
    code_iso4217: str
    name_in_english: str
    symbol: str

    def __init__(self, code_iso4217: str, name_in_english: str, symbol: str):
        self.code_iso4217 = code_iso4217
        self.name_in_english = name_in_english
        self.symbol = symbol

    def __str__(self):
        return f"{self.name_in_english} ({self.code_iso4217}; {self.symbol})"

    def __eq__(self, other):
        if other is None:
            return False
        if not isinstance(other, Currency):
            return False
        return self.code_iso4217 == other.code_iso4217

    def __hash__(self):
        return hash(self.code_iso4217)
