from .Language import Language
from .Country import Country


class CulturedLanguage:
    """A language, optionally combined with a country (a culture in the sense of RFC-5646/BCP-47, e.g. "de" or "de-AT").
    A culture without a country (e.g. "de") means the language in general and not the language in a certain country,
    so it is not equal to the culture of any country (e.g. "de" is not equal to "de-DE")."""
    __language: Language
    __country: Country  # None if the culture does not refer to a certain country (e.g. "de")

    def __init__(self, language: Language, country: Country):
        self.__language = language
        self.__country = country

    def __eq__(self, other):
        if other is None:
            return False
        if not isinstance(other, CulturedLanguage):
            return False
        return self.__language == other.__language and self.__country == other.__country

    def __hash__(self):
        return hash((self.__language, self.__country))

    def get_language(self) -> Language:
        return self.__language

    def country_is_available(self) -> bool:
        return self.__country is not None

    def get_country(self) -> Country:
        """Returns the country or None if the culture does not refer to a certain country (e.g. "de")."""
        return self.__country

    def get_abbreviation(self) -> str:
        """Returns the culture-code, e.g. "de-AT". If there is no country then only the ISO-639-1-code is returned, e.g. "de"."""
        if self.__country is None:
            return self.__language.abbreviation_iso639_1
        return f"{self.__language.abbreviation_iso639_1}-{self.__country.country_code}"

    def get_display_name_in_english(self) -> str:
        """Returns the English display-name, e.g. "German (Austria)". If there is no country then only the language-name is returned, e.g. "German"."""
        if self.__country is None:
            return self.__language.name_in_english
        else:
            return f"{self.__language.name_in_english} ({self.__country.common_name_in_english})"
