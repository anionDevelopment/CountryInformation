from .Language import Language


class Country:
    """An independent country. Two countries are equal if their common names in English are equal."""
    common_name_in_english: str
    official_name_in_english: str
    country_code: str
    country_code_iso3166_1_alpha_3: str
    flag_emoji: str
    languages: list[Language]

    def __init__(self, common_name_in_english: str, official_name_in_english: str, country_code: str, country_code_iso3166_1_alpha_3: str, flag_emoji: str, languages: list[Language]):
        self.common_name_in_english = common_name_in_english
        self.official_name_in_english = official_name_in_english
        self.country_code = country_code
        self.country_code_iso3166_1_alpha_3 = country_code_iso3166_1_alpha_3
        self.flag_emoji = flag_emoji
        self.languages = languages

    def __str__(self):
        languages = ", ".join([str(la) for la in self.languages])
        return f"{self.common_name_in_english} ({self.official_name_in_english}; {self.country_code}; {languages})"

    def __eq__(self, other):
        if other is None:
            return False
        if not isinstance(other, Country):
            return False
        return self.common_name_in_english == other.common_name_in_english

    def __hash__(self):
        return hash(self.common_name_in_english)
