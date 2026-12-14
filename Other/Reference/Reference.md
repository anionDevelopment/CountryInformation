# CountryInformation-reference

## Code-units-overview

![CodeUnits-Overview](./Technical/Diagrams/CodeUnits-Overview.svg)

## Features

| Id     | State     | Description                                                                               |
| ------ | --------- | ----------------------------------------------------------------------------------------- |
| feat-1 | available | Provides country- and language-information as a Python-package usable in Python-scripts.  |
| feat-2 | available | Provides the country- and language-information in the RFC-5646-/BCP-47-format.            |
| feat-3 | available | Provides the country- and language-information as CSV-files.                              |
| feat-4 | available | Provides the flags of the countries as SVG-files in Flags.zip.                            |
| feat-5 | available | Provides the language-codes used by the translation-frameworks Angular and Flutter.       |
| feat-6 | available | Provides the countries in which certain languages are commonly used as foreign languages. |

## Findings

| Id        | Priority | State | Description                                                                                                                                                                                                                          | Impact                                                                                                                                     | Notes                                                                                                                                                                                       |
| --------- | -------- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ~~BUG-1~~ | mid      | fixed | `CultureUtilities.get_cultured_language_from_culture_code` raised a `ValueError` for a bare language-code without a country of the same ISO 3166-1 alpha-2 code (e.g. `en`, `ja`, `zh`).                                             | Culture-codes of widely used languages could not be resolved.                                                                              | Existed since v1.0.14. Fixed in v1.0.19, covered by tests.                                                                                                                                  |
| ~~BUG-2~~ | mid      | fixed | For a bare language-code (e.g. `ar`) `CultureUtilities.get_cultured_language_from_culture_code` uses the country with the same ISO 3166-1 alpha-2 code as default-country, although that country is often unrelated to the language. | `get_country()` returns an unrelated country for 34 languages, for example Argentina for `ar` (Arabic) and El Salvador for `sv` (Swedish). | Fixed in v1.0.21: a bare language-code results in a culture without a country, so `get_country()` returns None (also for `de`), and `de` is not equal to `de-DE` anymore. Covered by tests. |
