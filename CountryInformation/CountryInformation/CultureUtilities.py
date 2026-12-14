from ScriptCollection.GeneralUtilities import GeneralUtilities
from .Country import Country
from .CulturedLanguage import CulturedLanguage
from .CacheForCountries import CacheForCountries
from .CacheForLanguages import CacheForLanguages
from .LanguageUtilities import LanguageUtilities


class CultureUtilities:
    __cache_for_countries: CacheForCountries
    __language_utilities: LanguageUtilities

    def __init__(self, cache_for_countries: CacheForCountries = None, cache_for_languages: CacheForLanguages = None):
        if cache_for_countries is None:
            cache_for_countries = CacheForCountries()
        self.__cache_for_countries = cache_for_countries
        self.__language_utilities = LanguageUtilities(cache_for_languages)

    @GeneralUtilities.check_arguments
    def get_cultured_language_from_culture_code(self, culture_code: str) -> CulturedLanguage:
        """Parses a culture-code like "de" or "de-AT" and resolves the according language and (if specified) country.
        A bare language-code (e.g. "de") results in a culture without a country, because it means the language in general
        and not the language in a certain country.
        Raises a ValueError if the language-code or the country-code is unknown."""
        language_code, separator, country_part = culture_code.partition("-")
        language = self.__language_utilities.get_language_from_iso639_1_code(language_code.lower())

        if separator:
            country = self.__get_country_by_country_code(country_part.upper())
            return CulturedLanguage(language, country)
        else:
            return CulturedLanguage(language, None)

    @GeneralUtilities.check_arguments
    def __getitem__(self, culture_code: str) -> CulturedLanguage:
        """Allows dict-like access, e.g. CultureUtilities()["de-AT"]."""
        return self.get_cultured_language_from_culture_code(culture_code)

    def __get_country_by_country_code(self, country_code: str) -> Country:
        for country in self.__cache_for_countries.get_all_countries():
            if country.country_code == country_code:
                return country
        raise ValueError(f"No country found with country-code \"{country_code}\".")
