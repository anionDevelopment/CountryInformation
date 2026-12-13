from ScriptCollection.GeneralUtilities import GeneralUtilities
from .Language import Language


class TranslationFrameworkLanguageCodeUtilities:
    """Provides the language-codes which must be used in translation-frameworks to address a certain language.
    By default the iso639-1-code is used. Languages where a framework expects another code are listed in the framework-specific exception-dictionaries (key: iso639-3-code; value: language-code for the framework)."""

    __angular_exceptions: dict[str, str] = {
        "fil": "fil",  # the iso639-1-code "tl" refers to Tagalog; Angular uses "fil" for Filipino.
    }

    __flutter_exceptions: dict[str, str] = {
        "fil": "fil",  # the iso639-1-code "tl" refers to Tagalog; Flutter uses "fil" for Filipino.
    }

    __android_exceptions: dict[str, str] = {
        "fil": "fil",  # the iso639-1-code "tl" refers to Tagalog; Android uses "fil" for Filipino.
    }

    @GeneralUtilities.check_arguments
    def get_angular_language_code(self, language: Language) -> str:
        return self.__get_language_code(language, self.__angular_exceptions)

    @GeneralUtilities.check_arguments
    def get_flutter_language_code(self, language: Language) -> str:
        return self.__get_language_code(language, self.__flutter_exceptions)

    @GeneralUtilities.check_arguments
    def get_android_language_code(self, language: Language) -> str:
        return self.__get_language_code(language, self.__android_exceptions)

    @GeneralUtilities.check_arguments
    def __get_language_code(self, language: Language, exceptions: dict[str, str]) -> str:
        if language.abbreviation_iso639_3 in exceptions:
            return exceptions[language.abbreviation_iso639_3]
        return language.abbreviation_iso639_1
