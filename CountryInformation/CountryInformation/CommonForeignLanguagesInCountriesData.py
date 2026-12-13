# The content of this file is maintained manually (it is not generated).
# Each country-code must be contained in the countries of CountryData, otherwise resolving the data fails.


class CommonForeignLanguagesInCountriesData:

    def get_common_foreign_languages_in_countries(self) -> dict[str, list[str]]:
        """Returns the countries (ISO-3166-1-alpha-2-codes) in which a language (ISO-639-3-code) is commonly used
        and which are therefore usually relevant as country-variant of that language (e.g. "deu" -> "AT" for "de-AT")."""
        return {
            "ara": [  # Arabic
                "DZ",  # Algeria
                "EG",  # Egypt
                "IQ",  # Iraq
                "LY",  # Libya
                "MA",  # Morocco
                "SD",  # Sudan
                "SY",  # Syria
                "TN",  # Tunisia
                "YE",  # Yemen
            ],
            "deu": [  # German
                "AT",  # Austria
                "CH",  # Switzerland
            ],
            "eng": [  # English
                "CA",  # Canada
                "GB",  # Great Britain
                "IN",  # India
            ],
            "fas": [  # Persian
                "AF",  # Afghanistan
            ],
            "fra": [  # French
                "CA",  # Canada
            ],
            "por": [  # Portuguese
                "AO",  # Angola
                "BR",  # Brazil
                "MZ",  # Mozambique
            ],
            "spa": [  # Spanish
                "AR",  # Argentina
                "BO",  # Bolivia
                "CL",  # Chile
                "CO",  # Colombia
                "CR",  # Costa Rica
                "CU",  # Cuba
                "DO",  # Dominican Republic
                "EC",  # Ecuador
                "GT",  # Guatemala
                "HN",  # Honduras
                "MX",  # Mexico
                "NI",  # Nicaragua
                "PA",  # Panama
                "PE",  # Peru
                "PY",  # Paraguay
                "SV",  # El Salvador
                "UY",  # Uruguay
                "VE",  # Venezuela
            ],
            "zho": [  # Chinese
                "SG",  # Singapore
            ],
        }
