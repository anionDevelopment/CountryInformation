from ScriptCollection.GeneralUtilities import GeneralUtilities
from .Country import Country
from .Language import Language
from .CulturedLanguage import CulturedLanguage
from .CountryUtilities import CountryUtilities
from .CultureUtilities import CultureUtilities
from .CacheForCountries import CacheForCountries
from .CacheForLanguages import CacheForLanguages
from .TranslationFrameworkLanguageCodeUtilities import TranslationFrameworkLanguageCodeUtilities
from .CommonForeignLanguagesInCountriesUtilities import CommonForeignLanguagesInCountriesUtilities

version = "1.0.22"
__version__ = version


class CountryInformationCore:
    """Entry-point of the library: Provides the country- and language-information.
    The data are loaded once per instance and cached, so it is recommended to reuse an instance."""
    __country_utilities: CountryUtilities
    __culture_utilities: CultureUtilities
    __cache_for_countries: CacheForCountries
    __translation_framework_language_code_utilities: TranslationFrameworkLanguageCodeUtilities
    __common_foreign_languages_in_countries_utilities: CommonForeignLanguagesInCountriesUtilities

    def __init__(self):
        self.__cache_for_countries = CacheForCountries()
        self.__cache_for_languages = CacheForLanguages()
        self.__country_utilities = CountryUtilities(self.__cache_for_countries)
        self.__culture_utilities = CultureUtilities(self.__cache_for_countries, self.__cache_for_languages)
        self.__translation_framework_language_code_utilities = TranslationFrameworkLanguageCodeUtilities()
        self.__common_foreign_languages_in_countries_utilities = CommonForeignLanguagesInCountriesUtilities(self.__cache_for_countries, self.__cache_for_languages)

    @GeneralUtilities.check_arguments
    def get_all_countries(self) -> list[Country]:
        """Returns all independent countries, sorted by their common name in English."""
        return self.__cache_for_countries.get_all_countries()

    @GeneralUtilities.check_arguments
    def get_all_languages(self) -> list[Language]:
        """Returns all languages which are spoken in at least one of the countries, sorted by their name in English.
        Every ISO-639-1-code is contained at most once. A language without an own ISO-639-1-code uses the ISO-639-1-code of a related language
        (e.g. Filipino uses "tl"). Regional variants without an own ISO-639-1-code (e.g. Swiss German) are not contained, they are replaced by
        the language which they are a variant of (e.g. German) when the data are generated."""
        return self.__cache_for_languages.get_all_languages()

    @GeneralUtilities.check_arguments
    def get_angular_language_code(self, language: Language) -> str:
        """Returns the language-code which Angular expects for the given language (usually the ISO-639-1-code, e.g. "fil" instead of "tl" for Filipino)."""
        return self.__translation_framework_language_code_utilities.get_angular_language_code(language)

    @GeneralUtilities.check_arguments
    def get_flutter_language_code(self, language: Language) -> str:
        """Returns the language-code which Flutter expects for the given language (usually the ISO-639-1-code, e.g. "fil" instead of "tl" for Filipino)."""
        return self.__translation_framework_language_code_utilities.get_flutter_language_code(language)

    @GeneralUtilities.check_arguments
    def get_android_language_code(self, language: Language) -> str:
        """Returns the language-code which Android expects for the given language in the resource-qualifiers and locales (usually the ISO-639-1-code, e.g. "fil" instead of "tl" for Filipino).
        The withdrawn codes which Android uses in the names of resource-folders (e.g. "iw" for Hebrew) are not considered here because they are only a detail of the folder-names."""
        return self.__translation_framework_language_code_utilities.get_android_language_code(language)

    @GeneralUtilities.check_arguments
    def get_all_common_culture_language_combinations(self) -> list[CulturedLanguage]:
        """Returns one culture (e.g. "de-AT") for each combination of a country and a language spoken in that country, sorted by the culture-code."""
        return self.__country_utilities.get_all_common_culture_language_combinations()

    @GeneralUtilities.check_arguments
    def get_common_foreign_languages_in_countries(self) -> dict[Language, list[Country]]:
        """Returns for certain languages the countries in which the language is commonly used and which are therefore
        usually relevant as country-variant of that language (e.g. German -> [Austria, Switzerland])."""
        return self.__common_foreign_languages_in_countries_utilities.get_common_foreign_languages_in_countries()

    @GeneralUtilities.check_arguments
    def get_cultured_language_from_culture_code(self, culture_code: str) -> CulturedLanguage:
        """Returns the culture for a culture-code like "de" or "de-AT". A bare language-code (e.g. "de") results in a culture without a country.
        Raises a ValueError if the language-code or the country-code is unknown.
        See CultureUtilities.get_cultured_language_from_culture_code for details."""
        return self.__culture_utilities.get_cultured_language_from_culture_code(culture_code)

    @GeneralUtilities.check_arguments
    def __getitem__(self, culture_code: str) -> CulturedLanguage:
        """Allows dict-like access, e.g. CountryInformationCore()["de-AT"]."""
        return self.__culture_utilities.get_cultured_language_from_culture_code(culture_code)
