from .Language import Language
from .Currency import Currency


class Country:
    """An independent country. Two countries are equal if their common names in English are equal."""
    common_name_in_english: str
    official_name_in_english: str
    country_code: str
    country_code_iso3166_1_alpha_3: str
    country_code_iso3166_1_numeric: str
    country_code_ioc: str
    """Code of the International Olympic Committee. Empty if the country does not have one."""
    flag_emoji: str
    languages: list[Language]
    currencies: list[Currency]
    capitals: list[str]
    region: str
    subregion: str
    top_level_domains: list[str]
    calling_codes: list[str]
    bordering_countries_iso3166_1_alpha_3: list[str]
    area_in_square_kilometers: float
    latitude: float
    longitude: float
    is_landlocked: bool
    is_un_member: bool
    demonym_in_english_female: str
    demonym_in_english_male: str
    alternative_spellings: list[str]

    def __init__(self, common_name_in_english: str, official_name_in_english: str, country_code: str, country_code_iso3166_1_alpha_3: str, country_code_iso3166_1_numeric: str, country_code_ioc: str, flag_emoji: str, languages: list[Language], currencies: list[Currency], capitals: list[str], region: str, subregion: str, top_level_domains: list[str], calling_codes: list[str], bordering_countries_iso3166_1_alpha_3: list[str], area_in_square_kilometers: float, latitude: float, longitude: float, is_landlocked: bool, is_un_member: bool, demonym_in_english_female: str, demonym_in_english_male: str, alternative_spellings: list[str]):
        self.common_name_in_english = common_name_in_english
        self.official_name_in_english = official_name_in_english
        self.country_code = country_code
        self.country_code_iso3166_1_alpha_3 = country_code_iso3166_1_alpha_3
        self.country_code_iso3166_1_numeric = country_code_iso3166_1_numeric
        self.country_code_ioc = country_code_ioc
        self.flag_emoji = flag_emoji
        self.languages = languages
        self.currencies = currencies
        self.capitals = capitals
        self.region = region
        self.subregion = subregion
        self.top_level_domains = top_level_domains
        self.calling_codes = calling_codes
        self.bordering_countries_iso3166_1_alpha_3 = bordering_countries_iso3166_1_alpha_3
        self.area_in_square_kilometers = area_in_square_kilometers
        self.latitude = latitude
        self.longitude = longitude
        self.is_landlocked = is_landlocked
        self.is_un_member = is_un_member
        self.demonym_in_english_female = demonym_in_english_female
        self.demonym_in_english_male = demonym_in_english_male
        self.alternative_spellings = alternative_spellings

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
