from ScriptCollection.GeneralUtilities import GeneralUtilities
from .Country import Country
from .Language import Language
from .CacheForCountries import CacheForCountries
from .CacheForLanguages import CacheForLanguages
from .LanguageUtilities import LanguageUtilities
from .CommonForeignLanguagesInCountriesData import CommonForeignLanguagesInCountriesData


class CommonForeignLanguagesInCountriesUtilities:
    __cache_for_countries: CacheForCountries
    __language_utilities: LanguageUtilities

    def __init__(self, cache_for_countries: CacheForCountries, cache_for_languages: CacheForLanguages):
        self.__cache_for_countries = cache_for_countries
        self.__language_utilities = LanguageUtilities(cache_for_languages)

    @GeneralUtilities.check_arguments
    def get_common_foreign_languages_in_countries(self) -> dict[Language, list[Country]]:
        result: dict[Language, list[Country]] = {}
        for language_code_iso639_3, country_codes in CommonForeignLanguagesInCountriesData().get_common_foreign_languages_in_countries().items():
            language = self.__language_utilities.get_language_from_code_iso639_3(language_code_iso639_3)
            result[language] = [self.__get_country_by_country_code(country_code) for country_code in country_codes]
        return result

    def __get_country_by_country_code(self, country_code: str) -> Country:
        for country in self.__cache_for_countries.get_all_countries():
            if country.country_code == country_code:
                return country
        raise ValueError(f"No country found with country-code \"{country_code}\".")
