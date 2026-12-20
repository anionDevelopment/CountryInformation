import os
import zipfile
import unittest
from ScriptCollection.GeneralUtilities import GeneralUtilities
from ..CountryInformation.Language import Language
from ..CountryInformation.Country import Country
from ..CountryInformation.CountryInformationCore import CountryInformationCore


class CountryInformation(unittest.TestCase):

    def test_get_all_countries(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        all_countries = ci.get_all_countries()

        # assert
        assert 0 < len(all_countries)
        # TODO add more assertions

    def test_get_all_countries_contains_alpha_3_country_code(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        all_countries = ci.get_all_countries()

        # assert
        austria = [country for country in all_countries if country.country_code == "AT"][0]
        assert austria.country_code_iso3166_1_alpha_3 == "AUT"

    def test_get_all_countries_contains_additional_country_data(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        all_countries = ci.get_all_countries()

        # assert
        switzerland = [country for country in all_countries if country.country_code == "CH"][0]
        assert switzerland.country_code_iso3166_1_numeric == "756"
        assert switzerland.country_code_ioc == "SUI"
        assert [currency.code_iso4217 for currency in switzerland.currencies] == ["CHF"]
        assert switzerland.currencies[0].name_in_english == "Swiss franc"
        assert switzerland.capitals == ["Bern"]
        assert switzerland.region == "Europe"
        assert switzerland.subregion == "Western Europe"
        assert switzerland.top_level_domains == [".ch"]
        assert switzerland.calling_codes == ["+41"]
        assert "DEU" in switzerland.bordering_countries_iso3166_1_alpha_3
        assert switzerland.area_in_square_kilometers == 41284.0
        assert switzerland.latitude == 47.0
        assert switzerland.longitude == 8.0
        assert switzerland.is_landlocked
        assert switzerland.is_un_member
        assert switzerland.demonym_in_english_female == "Swiss"
        assert switzerland.demonym_in_english_male == "Swiss"
        assert "Schweiz" in switzerland.alternative_spellings

    def test_get_all_countries_contains_country_without_currency(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        all_countries = ci.get_all_countries()

        # assert
        micronesia = [country for country in all_countries if country.country_code == "FM"][0]
        assert micronesia.currencies == []

    def test_get_all_languages(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        all_languages = ci.get_all_languages()

        # assert
        assert 0 < len(all_languages)
        # TODO add more assertions

    def test_get_all_languages_contains_filipino(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        all_languages = ci.get_all_languages()

        # assert
        filipino_languages = [language for language in all_languages if language.abbreviation_iso639_3 == "fil"]
        assert len(filipino_languages) == 1
        assert filipino_languages[0].name_in_english == "Filipino"
        assert filipino_languages[0].abbreviation_iso639_1 == "tl"

    def test_get_all_languages_does_not_contain_regional_variants_without_own_iso639_1_code(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        all_languages = ci.get_all_languages()

        # assert
        iso639_3_codes = [language.abbreviation_iso639_3 for language in all_languages]
        assert "bar" not in iso639_3_codes  # Austro-Bavarian German
        assert "gsw" not in iso639_3_codes  # Swiss German
        assert "prs" not in iso639_3_codes  # Dari

    def test_get_all_languages_contains_additional_widely_spoken_languages(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        all_languages = ci.get_all_languages()

        # assert
        iso639_1_codes = [language.abbreviation_iso639_1 for language in all_languages]
        for iso639_1_code in ["gu", "ha", "jv", "kn", "ku", "mr", "pa", "su", "te"]:
            assert iso639_1_code in iso639_1_codes, f"Language \"{iso639_1_code}\" is missing."

    def test_get_all_common_culture_language_combinations_contains_cultures_of_replaced_regional_variants(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        all_common_culture_language_combinations = ci.get_all_common_culture_language_combinations()

        # assert
        display_names = {cultured_language.get_abbreviation(): cultured_language.get_display_name_in_english() for cultured_language in all_common_culture_language_combinations}
        assert display_names["de-AT"] == "German (Austria)"
        assert display_names["de-CH"] == "German (Switzerland)"
        assert display_names["fa-AF"] == "Persian (Farsi) (Afghanistan)"

    def test_get_translation_framework_language_codes_for_german(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()
        german = [language for language in ci.get_all_languages() if language.abbreviation_iso639_3 == "deu"][0]

        # act
        angular_language_code = ci.get_angular_language_code(german)
        flutter_language_code = ci.get_flutter_language_code(german)
        android_language_code = ci.get_android_language_code(german)

        # assert
        assert angular_language_code == "de"
        assert flutter_language_code == "de"
        assert android_language_code == "de"

    def test_get_translation_framework_language_codes_for_filipino(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()
        filipino = [language for language in ci.get_all_languages() if language.abbreviation_iso639_3 == "fil"][0]

        # act
        angular_language_code = ci.get_angular_language_code(filipino)
        flutter_language_code = ci.get_flutter_language_code(filipino)
        android_language_code = ci.get_android_language_code(filipino)

        # assert
        assert angular_language_code == "fil"
        assert flutter_language_code == "fil"
        assert android_language_code == "fil"

    def test_get_all_common_culture_language_combinations(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        all_common_culture_language_combinations = ci.get_all_common_culture_language_combinations()

        # assert
        assert 0 < len(all_common_culture_language_combinations)
        # TODO add more assertions

    def test_get_common_foreign_languages_in_countries_for_german(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        common_foreign_languages_in_countries = ci.get_common_foreign_languages_in_countries()

        # assert
        german = [language for language in common_foreign_languages_in_countries if language.abbreviation_iso639_3 == "deu"][0]
        assert [country.country_code for country in common_foreign_languages_in_countries[german]] == ["AT", "CH"]

    def test_get_common_foreign_languages_in_countries_contains_only_known_countries(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()
        all_countries: list[Country] = ci.get_all_countries()

        # act
        common_foreign_languages_in_countries = ci.get_common_foreign_languages_in_countries()

        # assert
        assert 0 < len(common_foreign_languages_in_countries)
        for countries in common_foreign_languages_in_countries.values():
            assert 0 < len(countries)
            for country in countries:
                assert country in all_countries

    def test_get_cultured_language_from_culture_code_with_bare_language_code(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        cultured_language = ci.get_cultured_language_from_culture_code("de")

        # assert
        assert cultured_language.get_display_name_in_english() == "German"
        assert cultured_language.get_abbreviation() == "de"
        assert not cultured_language.country_is_available()

    def test_get_cultured_language_from_culture_code_with_bare_language_code_which_is_also_a_country_code(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        cultured_language = ci.get_cultured_language_from_culture_code("ar")  # "AR" is the country-code of Argentina, which is unrelated to Arabic

        # assert
        assert cultured_language.get_display_name_in_english() == "Arabic"
        assert cultured_language.get_country() is None

    def test_get_cultured_language_from_culture_code_bare_language_code_is_not_equal_to_culture_of_country(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()
        german_in_germany = ci.get_cultured_language_from_culture_code("de-DE")

        # act
        german = ci.get_cultured_language_from_culture_code("de")

        # assert
        assert german != german_in_germany

    def test_get_cultured_language_from_culture_code_with_language_and_country_code(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        cultured_language = ci.get_cultured_language_from_culture_code("de-AT")

        # assert
        assert cultured_language.get_display_name_in_english() == "German (Austria)"
        assert cultured_language.get_country().flag_emoji == "🇦🇹"

    def test_get_cultured_language_from_culture_code_with_explicit_home_country_code(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        cultured_language = ci.get_cultured_language_from_culture_code("de-DE")

        # assert
        assert cultured_language.get_display_name_in_english() == "German (Germany)"
        assert cultured_language.get_country().flag_emoji == "🇩🇪"

    def test_get_cultured_language_from_culture_code_for_filipino(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        cultured_language = ci.get_cultured_language_from_culture_code("tl-PH")

        # assert
        assert cultured_language.get_display_name_in_english() == "Filipino (Philippines)"
        assert cultured_language.get_abbreviation() == "tl-PH"
        assert cultured_language.get_country().flag_emoji == "🇵🇭"

    def test_get_cultured_language_from_culture_code_with_unknown_country_code(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act/assert
        with self.assertRaises(ValueError):
            ci.get_cultured_language_from_culture_code("de-XX")

    def test_get_cultured_language_from_culture_code_with_bare_language_code_which_is_no_country_code(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        cultured_language = ci.get_cultured_language_from_culture_code("en")

        # assert
        assert cultured_language.get_display_name_in_english() == "English"
        assert cultured_language.get_abbreviation() == "en"
        assert not cultured_language.country_is_available()

    def test_get_cultured_language_from_culture_code_with_lowercase_country_code(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        cultured_language = ci.get_cultured_language_from_culture_code("de-at")

        # assert
        assert cultured_language.get_abbreviation() == "de-AT"

    def test_get_cultured_language_from_culture_code_with_unknown_language_code(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act/assert
        with self.assertRaises(ValueError):
            ci.get_cultured_language_from_culture_code("zz")

    def test_get_cultured_language_from_culture_code_with_empty_culture_code(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act/assert
        with self.assertRaises(ValueError):
            ci.get_cultured_language_from_culture_code("")

    def test_get_cultured_language_from_culture_code_with_empty_country_code(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act/assert
        with self.assertRaises(ValueError):
            ci.get_cultured_language_from_culture_code("de-")

    def test_get_cultured_language_via_dict_access(self) -> None:

        # arrange
        ci: CountryInformationCore = CountryInformationCore()

        # act
        cultured_language = ci["de-AT"]

        # assert
        assert cultured_language.get_display_name_in_english() == "German (Austria)"
        assert cultured_language.get_country().flag_emoji == "🇦🇹"

    def __assert_no_duplicates(self,objects:set[str],attribute_name:str):
        seen = set()
        for obj in objects:
            if obj in seen:
                raise ValueError(f"Duplicate found for attribute {attribute_name}: {obj}")
            seen.add(obj)

    def __assert_no_duplicated_country_entries(self,all_countries:list[Country]):
        self.__assert_no_duplicates([x.common_name_in_english for x in all_countries],"common_name_in_english")
        self.__assert_no_duplicates([x.country_code for x in all_countries],"country_code")
        self.__assert_no_duplicates([x.official_name_in_english for x in all_countries],"official_name_in_english")
        self.__assert_no_duplicates([x.country_code_iso3166_1_alpha_3 for x in all_countries],"country_code_iso3166_1_alpha_3")

    def __assert_no_duplicated_language_entries(self,all_languages:list[Language]):
        self.__assert_no_duplicates([x.abbreviation_iso639_3 for x in all_languages],"abbreviation_iso639_3")

    def __assert_csv_column_has_no_duplicates(self, csv_file: str, column_index: int, column_name: str) -> None:
        # reads the written file (and not the data it was created from) so that the check covers what the consumers of the file actually get.
        values = [line.split(";")[column_index] for line in GeneralUtilities.read_lines_from_file(csv_file)]
        self.__assert_no_duplicates(values, f"{column_name} in {os.path.basename(csv_file)}")

    def __assert_csv_file_has_column_count(self, csv_file: str, expected_column_count: int) -> None:
        # ensures that no value contains the column-separator.
        for line in GeneralUtilities.read_lines_from_file(csv_file):
            assert len(line.split(";")) == expected_column_count, f"Line \"{line}\" in \"{os.path.basename(csv_file)}\" does not have {expected_column_count} columns."

    def __to_csv_list(self, values: list[str]) -> str:
        # "," is used as separator for lists (like in CommonForeignLanguagesInCountries.csv), so it must not occur in the items.
        for value in values:
            assert "," not in value and ";" not in value, f"Value \"{value}\" contains a separator."
        return ",".join(values)

    def __to_csv_bool(self, value: bool) -> str:
        return "true" if value else "false"

    def __get_countries_csv_line(self, country: Country) -> str:
        columns: list[str] = [
            country.common_name_in_english,
            country.country_code,
            country.official_name_in_english,
            country.country_code_iso3166_1_alpha_3,
            country.flag_emoji,
            country.country_code_iso3166_1_numeric,
            self.__to_csv_list([language.abbreviation_iso639_3 for language in country.languages]),
            self.__to_csv_list([currency.code_iso4217 for currency in country.currencies]),
            self.__to_csv_list([currency.name_in_english for currency in country.currencies]),
            self.__to_csv_list([currency.symbol for currency in country.currencies]),
            self.__to_csv_list(country.capitals),
            self.__to_csv_list(country.top_level_domains),
            self.__to_csv_list(country.calling_codes),
            self.__to_csv_list(country.bordering_countries_iso3166_1_alpha_3),
            str(country.area_in_square_kilometers),
            self.__to_csv_bool(country.is_landlocked),
            self.__to_csv_bool(country.is_un_member),
        ]
        return ";".join(columns)

    def __assert_csv_files_have_lf_line_endings(self, folder: str) -> None:
        # the generated files must be identical on every operating-system, so they must only contain LF as line-ending.
        for file_name in sorted(os.listdir(folder)):
            if file_name.endswith(".csv"):
                with open(os.path.join(folder, file_name), "rb") as file:
                    assert b"\r" not in file.read(), f"File \"{file_name}\" contains CR, but only LF is allowed as line-ending."

    def __create_zip_file(self, source_folder: str, folder_name_in_zip_file: str, zip_file: str) -> None:
        # entries are sorted and have a fixed timestamp so that the zip-file only changes when the content changes.
        fixed_timestamp = (1980, 1, 1, 0, 0, 0)
        with zipfile.ZipFile(zip_file, "w") as zip_file_object:
            for file_name in sorted(os.listdir(source_folder)):
                zip_entry = zipfile.ZipInfo(f"{folder_name_in_zip_file}/{file_name}", fixed_timestamp)
                zip_entry.compress_type = zipfile.ZIP_DEFLATED
                # by default python sets the creating operating-system of the current machine (0 on Windows, 3 on unix-like systems).
                # It is fixed to unix (like in the container-based pipeline) so that the zip-file is identical on every operating-system.
                zip_entry.create_system = 3
                with open(os.path.join(source_folder, file_name), "rb") as source_file:
                    zip_file_object.writestr(zip_entry, source_file.read())

    def test_generate_artifacts(self) -> None:  # just to see in the artifacts which data are available in the library

        ci: CountryInformationCore = CountryInformationCore()
        current_folder: str = os.path.dirname(__file__)
        target_folder = GeneralUtilities.resolve_relative_path("../Other/Resources/Data", current_folder)
        GeneralUtilities.ensure_folder_exists_and_is_empty(target_folder)

        all_countries: list[Country] = ci.get_all_countries()
        countries_file = os.path.join(target_folder, "Countries.csv")
        GeneralUtilities.ensure_file_exists(countries_file)
        countries_lines = [self.__get_countries_csv_line(country) for country in all_countries]
        GeneralUtilities.write_lines_to_file(countries_file, countries_lines)
        self.__assert_no_duplicated_country_entries(all_countries)
        self.__assert_csv_file_has_column_count(countries_file, 17)
        self.__assert_csv_column_has_no_duplicates(countries_file, 1, "iso3166-1-alpha-2-code")

        flags_source_folder = GeneralUtilities.resolve_relative_path("../Other/Resources/RawData/Flags", current_folder)
        flags_zip_file = os.path.join(target_folder, "Flags.zip")
        self.__create_zip_file(flags_source_folder, "flags", flags_zip_file)

        all_languages: list[Language] = ci.get_all_languages()
        languages_file = os.path.join(target_folder, "Languages.csv")
        GeneralUtilities.ensure_file_exists(languages_file)
        language_lines = [f"{language.name_in_english};{language.abbreviation_iso639_1};{language.abbreviation_iso639_3}" for language in all_languages]
        GeneralUtilities.write_lines_to_file(languages_file, language_lines)
        self.__assert_no_duplicated_language_entries(all_languages)
        self.__assert_csv_column_has_no_duplicates(languages_file, 1, "iso639-1-code")

        framework_notations_of_languages_file = os.path.join(target_folder, "FrameworkNotationsOfLanguages.csv")  # columns: language;iso639-1-code;iso639-3-code;angular-notation;flutter-notation;android-notation
        GeneralUtilities.ensure_file_exists(framework_notations_of_languages_file)
        framework_notations_of_languages_lines = [f"{language.name_in_english};{language.abbreviation_iso639_1};{language.abbreviation_iso639_3};{ci.get_angular_language_code(language)};{ci.get_flutter_language_code(language)};{ci.get_android_language_code(language)}" for language in all_languages]
        GeneralUtilities.write_lines_to_file(framework_notations_of_languages_file, framework_notations_of_languages_lines)

        all_common_culture_language_combinations = ci.get_all_common_culture_language_combinations()
        common_culture_language_combinations_file = os.path.join(target_folder, "CommonCultureLanguageCombinations.csv")
        GeneralUtilities.ensure_file_exists(common_culture_language_combinations_file)
        common_culture_language_combinations_lines = [f"{common_culture_language_combination.get_abbreviation()}" for common_culture_language_combination in all_common_culture_language_combinations]
        GeneralUtilities.write_lines_to_file(common_culture_language_combinations_file, common_culture_language_combinations_lines)

        languages_with_fallback_language_file = os.path.join(target_folder, "LanguagesWithFallbackLanguage.csv")  # usual fallback-language for translations in IT-systems (i18n)
        GeneralUtilities.ensure_file_exists(languages_with_fallback_language_file)
        base_language: str = "en"
        languages_with_fallback_language_entries: set[str] = set()
        for language in all_languages:
            entry: str = language.abbreviation_iso639_1+";"
            if language.abbreviation_iso639_1 != base_language:
                entry = entry+base_language
            languages_with_fallback_language_entries.add(entry)
        for common_culture_language_combination in all_common_culture_language_combinations:
            entry: str = f"{common_culture_language_combination.get_abbreviation()};{common_culture_language_combination.get_language().abbreviation_iso639_1}"
            languages_with_fallback_language_entries.add(entry)
        GeneralUtilities.write_lines_to_file(languages_with_fallback_language_file, sorted(languages_with_fallback_language_entries, key=lambda entry: entry))

        common_foreign_languages_in_countries_file = os.path.join(target_folder, "CommonForeignLanguagesInCountries.csv")  # columns: iso639-3-code;comma-separated-list-of-iso3166-1-alpha-2-country-codes
        GeneralUtilities.ensure_file_exists(common_foreign_languages_in_countries_file)
        common_foreign_languages_in_countries_lines = [f"{language.abbreviation_iso639_3};{','.join([country.country_code for country in countries])}" for language, countries in ci.get_common_foreign_languages_in_countries().items()]
        GeneralUtilities.write_lines_to_file(common_foreign_languages_in_countries_file, common_foreign_languages_in_countries_lines)

        self.__assert_csv_files_have_lf_line_endings(target_folder)

        artefacts_folder = GeneralUtilities.resolve_relative_path("../Other/Artifacts/Data", current_folder)
        GeneralUtilities.ensure_folder_exists_and_is_empty(artefacts_folder)
        GeneralUtilities.copy_content_of_folder(target_folder, artefacts_folder)
