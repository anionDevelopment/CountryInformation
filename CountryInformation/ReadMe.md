# CountryInformation

CountryInformation is a Python-library which provides country- and language-information (country-names, ISO 3166-1-country-codes, ISO 639-1-/ISO 639-3-language-codes, flag-emojis, official languages, currencies, capitals, regions, top-level-domains, calling-codes, neighboring countries, area, coordinates, demonyms and culture-codes in the RFC 5646/BCP 47-format) in a way which is well processable programmatically.
The data are based on [countries](https://github.com/mledoze/countries) and contain only independent countries.

## Installation

```bash
pip install countryinformation
```

Python 3.10 or newer is required.

## Usage

`CountryInformationCore` is the entry-point of the library.

```python
from CountryInformation.CountryInformationCore import CountryInformationCore

country_information = CountryInformationCore()

# Resolve a culture-code (RFC-5646/BCP-47)
culture = country_information["de-AT"]
print(culture.get_display_name_in_english())  # German (Austria)
print(culture.get_country().country_code_iso3166_1_alpha_3)  # AUT

# List all cultures (combinations of a country and a language spoken there)
for culture in country_information.get_all_common_culture_language_combinations()[:3]:
    print(culture.get_abbreviation())  # af-NA, af-ZA, am-ET

# Language-code for a translation-framework
filipino = country_information["tl"].get_language()
print(country_information.get_angular_language_code(filipino))  # fil
```

Further functions:

- `get_all_countries()`: All countries.
- `get_all_languages()`: All languages.
- `get_flutter_language_code(language)`: Language-code for Flutter.
- `get_android_language_code(language)`: Language-code for Android.
- `get_common_foreign_languages_in_countries()`: Countries in which certain languages are commonly used (for example German: Austria, Switzerland).

Unknown language- or country-codes raise a `ValueError`.

## License

The data and the library are licensed under the ODC Open Database License (ODbL), the same license as [countries](https://github.com/mledoze/countries).
