# The content of this file is generated.
from .Country import Country
from .Currency import Currency
from .Language import Language
from .LanguageUtilities import LanguageUtilities
from .LanguageCodeConversionUtilities import LanguageCodeConversionUtilities


class CountryData:
    def get_all_countries(self) -> list[Country]:
        result:list[Country] = []
        language_utilities: LanguageUtilities = LanguageUtilities(None)

        languages_for_AF: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fas"):
            languages_for_AF.append(language_utilities.get_language_from_code_iso639_3("fas"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("pus"):
            languages_for_AF.append(language_utilities.get_language_from_code_iso639_3("pus"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tuk"):
            languages_for_AF.append(language_utilities.get_language_from_code_iso639_3("tuk"))
        result.append(Country(
            'Afghanistan',
            'Islamic Republic of Afghanistan',
            'AF',
            'AFG',
            flag_emoji='🇦🇫',
            languages=languages_for_AF,
            currencies=[Currency('AFN', 'Afghan afghani', '؋')],
            country_code_iso3166_1_numeric='004',
            country_code_ioc='AFG',
            capitals=['Kabul'],
            region='Asia',
            subregion='Southern Asia',
            top_level_domains=['.af'],
            calling_codes=['+93'],
            bordering_countries_iso3166_1_alpha_3=['IRN', 'PAK', 'TKM', 'UZB', 'TJK', 'CHN'],
            area_in_square_kilometers=652230.0,
            latitude=33.0,
            longitude=65.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Afghan',
            demonym_in_english_male='Afghan',
            alternative_spellings=['AF', 'Afġānistān'],
        ))
        
        languages_for_AL: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("sqi"):
            languages_for_AL.append(language_utilities.get_language_from_code_iso639_3("sqi"))
        result.append(Country(
            'Albania',
            'Republic of Albania',
            'AL',
            'ALB',
            flag_emoji='🇦🇱',
            languages=languages_for_AL,
            currencies=[Currency('ALL', 'Albanian lek', 'L')],
            country_code_iso3166_1_numeric='008',
            country_code_ioc='ALB',
            capitals=['Tirana'],
            region='Europe',
            subregion='Southeast Europe',
            top_level_domains=['.al'],
            calling_codes=['+355'],
            bordering_countries_iso3166_1_alpha_3=['MNE', 'GRC', 'MKD', 'UNK'],
            area_in_square_kilometers=28748.0,
            latitude=41.0,
            longitude=20.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Albanian',
            demonym_in_english_male='Albanian',
            alternative_spellings=['AL', 'Shqipëri', 'Shqipëria', 'Shqipnia'],
        ))
        
        languages_for_DZ: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_DZ.append(language_utilities.get_language_from_code_iso639_3("ara"))
        result.append(Country(
            'Algeria',
            "People's Democratic Republic of Algeria",
            'DZ',
            'DZA',
            flag_emoji='🇩🇿',
            languages=languages_for_DZ,
            currencies=[Currency('DZD', 'Algerian dinar', 'د.ج')],
            country_code_iso3166_1_numeric='012',
            country_code_ioc='ALG',
            capitals=['Algiers'],
            region='Africa',
            subregion='Northern Africa',
            top_level_domains=['.dz', 'الجزائر.'],
            calling_codes=['+213'],
            bordering_countries_iso3166_1_alpha_3=['TUN', 'LBY', 'NER', 'ESH', 'MRT', 'MLI', 'MAR'],
            area_in_square_kilometers=2381741.0,
            latitude=28.0,
            longitude=3.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Algerian',
            demonym_in_english_male='Algerian',
            alternative_spellings=['DZ', 'Dzayer', 'Algérie'],
        ))
        
        languages_for_AD: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("cat"):
            languages_for_AD.append(language_utilities.get_language_from_code_iso639_3("cat"))
        result.append(Country(
            'Andorra',
            'Principality of Andorra',
            'AD',
            'AND',
            flag_emoji='🇦🇩',
            languages=languages_for_AD,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='020',
            country_code_ioc='AND',
            capitals=['Andorra la Vella'],
            region='Europe',
            subregion='Southern Europe',
            top_level_domains=['.ad'],
            calling_codes=['+376'],
            bordering_countries_iso3166_1_alpha_3=['FRA', 'ESP'],
            area_in_square_kilometers=468.0,
            latitude=42.5,
            longitude=1.5,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Andorran',
            demonym_in_english_male='Andorran',
            alternative_spellings=['AD', 'Principality of Andorra', "Principat d'Andorra"],
        ))
        
        languages_for_AO: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("por"):
            languages_for_AO.append(language_utilities.get_language_from_code_iso639_3("por"))
        result.append(Country(
            'Angola',
            'Republic of Angola',
            'AO',
            'AGO',
            flag_emoji='🇦🇴',
            languages=languages_for_AO,
            currencies=[Currency('AOA', 'Angolan kwanza', 'Kz')],
            country_code_iso3166_1_numeric='024',
            country_code_ioc='ANG',
            capitals=['Luanda'],
            region='Africa',
            subregion='Middle Africa',
            top_level_domains=['.ao'],
            calling_codes=['+244'],
            bordering_countries_iso3166_1_alpha_3=['COG', 'COD', 'ZMB', 'NAM'],
            area_in_square_kilometers=1246700.0,
            latitude=-12.5,
            longitude=18.5,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Angolan',
            demonym_in_english_male='Angolan',
            alternative_spellings=['AO', 'República de Angola', "ʁɛpublika de an'ɡɔla"],
        ))
        
        languages_for_AG: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_AG.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Antigua and Barbuda',
            'Antigua and Barbuda',
            'AG',
            'ATG',
            flag_emoji='🇦🇬',
            languages=languages_for_AG,
            currencies=[Currency('XCD', 'Eastern Caribbean dollar', '$')],
            country_code_iso3166_1_numeric='028',
            country_code_ioc='ANT',
            capitals=["Saint John's"],
            region='Americas',
            subregion='Caribbean',
            top_level_domains=['.ag'],
            calling_codes=['+1268'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=442.0,
            latitude=17.05,
            longitude=-61.8,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Antiguan, Barbudan',
            demonym_in_english_male='Antiguan, Barbudan',
            alternative_spellings=['AG'],
        ))
        
        languages_for_AR: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("grn"):
            languages_for_AR.append(language_utilities.get_language_from_code_iso639_3("grn"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_AR.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Argentina',
            'Argentine Republic',
            'AR',
            'ARG',
            flag_emoji='🇦🇷',
            languages=languages_for_AR,
            currencies=[Currency('ARS', 'Argentine peso', '$')],
            country_code_iso3166_1_numeric='032',
            country_code_ioc='ARG',
            capitals=['Buenos Aires'],
            region='Americas',
            subregion='South America',
            top_level_domains=['.ar'],
            calling_codes=['+54'],
            bordering_countries_iso3166_1_alpha_3=['BOL', 'BRA', 'CHL', 'PRY', 'URY'],
            area_in_square_kilometers=2780400.0,
            latitude=-34.0,
            longitude=-64.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Argentine',
            demonym_in_english_male='Argentine',
            alternative_spellings=['AR', 'Argentine Republic', 'República Argentina'],
        ))
        
        languages_for_AM: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("hye"):
            languages_for_AM.append(language_utilities.get_language_from_code_iso639_3("hye"))
        result.append(Country(
            'Armenia',
            'Republic of Armenia',
            'AM',
            'ARM',
            flag_emoji='🇦🇲',
            languages=languages_for_AM,
            currencies=[Currency('AMD', 'Armenian dram', '֏')],
            country_code_iso3166_1_numeric='051',
            country_code_ioc='ARM',
            capitals=['Yerevan'],
            region='Asia',
            subregion='Western Asia',
            top_level_domains=['.am'],
            calling_codes=['+374'],
            bordering_countries_iso3166_1_alpha_3=['AZE', 'GEO', 'IRN', 'TUR'],
            area_in_square_kilometers=29743.0,
            latitude=40.0,
            longitude=45.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Armenian',
            demonym_in_english_male='Armenian',
            alternative_spellings=['AM', 'Hayastan', 'Republic of Armenia', 'Հայաստանի Հանրապետություն'],
        ))
        
        languages_for_AU: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_AU.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Australia',
            'Commonwealth of Australia',
            'AU',
            'AUS',
            flag_emoji='🇦🇺',
            languages=languages_for_AU,
            currencies=[Currency('AUD', 'Australian dollar', '$')],
            country_code_iso3166_1_numeric='036',
            country_code_ioc='AUS',
            capitals=['Canberra'],
            region='Oceania',
            subregion='Australia and New Zealand',
            top_level_domains=['.au'],
            calling_codes=['+61'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=7692024.0,
            latitude=-27.0,
            longitude=133.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Australian',
            demonym_in_english_male='Australian',
            alternative_spellings=['AU'],
        ))
        
        languages_for_AT: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("deu"):
            languages_for_AT.append(language_utilities.get_language_from_code_iso639_3("deu"))
        result.append(Country(
            'Austria',
            'Republic of Austria',
            'AT',
            'AUT',
            flag_emoji='🇦🇹',
            languages=languages_for_AT,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='040',
            country_code_ioc='AUT',
            capitals=['Vienna'],
            region='Europe',
            subregion='Central Europe',
            top_level_domains=['.at'],
            calling_codes=['+43'],
            bordering_countries_iso3166_1_alpha_3=['CZE', 'DEU', 'HUN', 'ITA', 'LIE', 'SVK', 'SVN', 'CHE'],
            area_in_square_kilometers=83871.0,
            latitude=47.33333333,
            longitude=13.33333333,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Austrian',
            demonym_in_english_male='Austrian',
            alternative_spellings=['AT', 'Osterreich', 'Oesterreich'],
        ))
        
        languages_for_AZ: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("aze"):
            languages_for_AZ.append(language_utilities.get_language_from_code_iso639_3("aze"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("rus"):
            languages_for_AZ.append(language_utilities.get_language_from_code_iso639_3("rus"))
        result.append(Country(
            'Azerbaijan',
            'Republic of Azerbaijan',
            'AZ',
            'AZE',
            flag_emoji='🇦🇿',
            languages=languages_for_AZ,
            currencies=[Currency('AZN', 'Azerbaijani manat', '₼')],
            country_code_iso3166_1_numeric='031',
            country_code_ioc='AZE',
            capitals=['Baku'],
            region='Asia',
            subregion='Western Asia',
            top_level_domains=['.az'],
            calling_codes=['+994'],
            bordering_countries_iso3166_1_alpha_3=['ARM', 'GEO', 'IRN', 'RUS', 'TUR'],
            area_in_square_kilometers=86600.0,
            latitude=40.5,
            longitude=47.5,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Azerbaijani',
            demonym_in_english_male='Azerbaijani',
            alternative_spellings=['AZ', 'Republic of Azerbaijan', 'Azərbaycan Respublikası'],
        ))
        
        languages_for_BS: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_BS.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Bahamas',
            'Commonwealth of the Bahamas',
            'BS',
            'BHS',
            flag_emoji='🇧🇸',
            languages=languages_for_BS,
            currencies=[Currency('BSD', 'Bahamian dollar', '$'), Currency('USD', 'United States dollar', '$')],
            country_code_iso3166_1_numeric='044',
            country_code_ioc='BAH',
            capitals=['Nassau'],
            region='Americas',
            subregion='Caribbean',
            top_level_domains=['.bs'],
            calling_codes=['+1242'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=13943.0,
            latitude=24.25,
            longitude=-76.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Bahamian',
            demonym_in_english_male='Bahamian',
            alternative_spellings=['BS', 'Commonwealth of the Bahamas'],
        ))
        
        languages_for_BH: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_BH.append(language_utilities.get_language_from_code_iso639_3("ara"))
        result.append(Country(
            'Bahrain',
            'Kingdom of Bahrain',
            'BH',
            'BHR',
            flag_emoji='🇧🇭',
            languages=languages_for_BH,
            currencies=[Currency('BHD', 'Bahraini dinar', '.د.ب')],
            country_code_iso3166_1_numeric='048',
            country_code_ioc='BRN',
            capitals=['Manama'],
            region='Asia',
            subregion='Western Asia',
            top_level_domains=['.bh'],
            calling_codes=['+973'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=765.0,
            latitude=26.0,
            longitude=50.55,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Bahraini',
            demonym_in_english_male='Bahraini',
            alternative_spellings=['BH', 'Kingdom of Bahrain', 'Mamlakat al-Baḥrayn'],
        ))
        
        languages_for_BD: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ben"):
            languages_for_BD.append(language_utilities.get_language_from_code_iso639_3("ben"))
        result.append(Country(
            'Bangladesh',
            "People's Republic of Bangladesh",
            'BD',
            'BGD',
            flag_emoji='🇧🇩',
            languages=languages_for_BD,
            currencies=[Currency('BDT', 'Bangladeshi taka', '৳')],
            country_code_iso3166_1_numeric='050',
            country_code_ioc='BAN',
            capitals=['Dhaka'],
            region='Asia',
            subregion='Southern Asia',
            top_level_domains=['.bd'],
            calling_codes=['+880'],
            bordering_countries_iso3166_1_alpha_3=['MMR', 'IND'],
            area_in_square_kilometers=147570.0,
            latitude=24.0,
            longitude=90.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Bangladeshi',
            demonym_in_english_male='Bangladeshi',
            alternative_spellings=['BD', "People's Republic of Bangladesh", 'Gônôprôjatôntri Bangladesh'],
        ))
        
        languages_for_BB: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_BB.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Barbados',
            'Barbados',
            'BB',
            'BRB',
            flag_emoji='🇧🇧',
            languages=languages_for_BB,
            currencies=[Currency('BBD', 'Barbadian dollar', '$')],
            country_code_iso3166_1_numeric='052',
            country_code_ioc='BAR',
            capitals=['Bridgetown'],
            region='Americas',
            subregion='Caribbean',
            top_level_domains=['.bb'],
            calling_codes=['+1246'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=430.0,
            latitude=13.16666666,
            longitude=-59.53333333,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Barbadian',
            demonym_in_english_male='Barbadian',
            alternative_spellings=['BB'],
        ))
        
        languages_for_BY: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("bel"):
            languages_for_BY.append(language_utilities.get_language_from_code_iso639_3("bel"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("rus"):
            languages_for_BY.append(language_utilities.get_language_from_code_iso639_3("rus"))
        result.append(Country(
            'Belarus',
            'Republic of Belarus',
            'BY',
            'BLR',
            flag_emoji='🇧🇾',
            languages=languages_for_BY,
            currencies=[Currency('BYN', 'Belarusian ruble', 'Br')],
            country_code_iso3166_1_numeric='112',
            country_code_ioc='BLR',
            capitals=['Minsk'],
            region='Europe',
            subregion='Eastern Europe',
            top_level_domains=['.by'],
            calling_codes=['+375'],
            bordering_countries_iso3166_1_alpha_3=['LVA', 'LTU', 'POL', 'RUS', 'UKR'],
            area_in_square_kilometers=207600.0,
            latitude=53.0,
            longitude=28.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Belarusian',
            demonym_in_english_male='Belarusian',
            alternative_spellings=['BY', 'Bielaruś', 'Republic of Belarus', 'Белоруссия', 'Республика Белоруссия'],
        ))
        
        languages_for_BE: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("deu"):
            languages_for_BE.append(language_utilities.get_language_from_code_iso639_3("deu"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_BE.append(language_utilities.get_language_from_code_iso639_3("fra"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("nld"):
            languages_for_BE.append(language_utilities.get_language_from_code_iso639_3("nld"))
        result.append(Country(
            'Belgium',
            'Kingdom of Belgium',
            'BE',
            'BEL',
            flag_emoji='🇧🇪',
            languages=languages_for_BE,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='056',
            country_code_ioc='BEL',
            capitals=['Brussels'],
            region='Europe',
            subregion='Western Europe',
            top_level_domains=['.be'],
            calling_codes=['+32'],
            bordering_countries_iso3166_1_alpha_3=['FRA', 'DEU', 'LUX', 'NLD'],
            area_in_square_kilometers=30528.0,
            latitude=50.83333333,
            longitude=4.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Belgian',
            demonym_in_english_male='Belgian',
            alternative_spellings=['BE', 'België', 'Belgie', 'Belgien', 'Belgique', 'Kingdom of Belgium', 'Koninkrijk België', 'Royaume de Belgique', 'Königreich Belgien'],
        ))
        
        languages_for_BZ: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("bjz"):
            languages_for_BZ.append(language_utilities.get_language_from_code_iso639_3("bjz"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_BZ.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_BZ.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Belize',
            'Belize',
            'BZ',
            'BLZ',
            flag_emoji='🇧🇿',
            languages=languages_for_BZ,
            currencies=[Currency('BZD', 'Belize dollar', '$')],
            country_code_iso3166_1_numeric='084',
            country_code_ioc='BIZ',
            capitals=['Belmopan'],
            region='Americas',
            subregion='Central America',
            top_level_domains=['.bz'],
            calling_codes=['+501'],
            bordering_countries_iso3166_1_alpha_3=['GTM', 'MEX'],
            area_in_square_kilometers=22966.0,
            latitude=17.25,
            longitude=-88.75,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Belizean',
            demonym_in_english_male='Belizean',
            alternative_spellings=['BZ'],
        ))
        
        languages_for_BJ: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_BJ.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'Benin',
            'Republic of Benin',
            'BJ',
            'BEN',
            flag_emoji='🇧🇯',
            languages=languages_for_BJ,
            currencies=[Currency('XOF', 'West African CFA franc', 'Fr')],
            country_code_iso3166_1_numeric='204',
            country_code_ioc='BEN',
            capitals=['Porto-Novo'],
            region='Africa',
            subregion='Western Africa',
            top_level_domains=['.bj'],
            calling_codes=['+229'],
            bordering_countries_iso3166_1_alpha_3=['BFA', 'NER', 'NGA', 'TGO'],
            area_in_square_kilometers=112622.0,
            latitude=9.5,
            longitude=2.25,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Beninese',
            demonym_in_english_male='Beninese',
            alternative_spellings=['BJ', 'Republic of Benin', 'République du Bénin'],
        ))
        
        languages_for_BT: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("dzo"):
            languages_for_BT.append(language_utilities.get_language_from_code_iso639_3("dzo"))
        result.append(Country(
            'Bhutan',
            'Kingdom of Bhutan',
            'BT',
            'BTN',
            flag_emoji='🇧🇹',
            languages=languages_for_BT,
            currencies=[Currency('BTN', 'Bhutanese ngultrum', 'Nu.'), Currency('INR', 'Indian rupee', '₹')],
            country_code_iso3166_1_numeric='064',
            country_code_ioc='BHU',
            capitals=['Thimphu'],
            region='Asia',
            subregion='Southern Asia',
            top_level_domains=['.bt'],
            calling_codes=['+975'],
            bordering_countries_iso3166_1_alpha_3=['CHN', 'IND'],
            area_in_square_kilometers=38394.0,
            latitude=27.5,
            longitude=90.5,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Bhutanese',
            demonym_in_english_male='Bhutanese',
            alternative_spellings=['BT', 'Kingdom of Bhutan'],
        ))
        
        languages_for_BO: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("aym"):
            languages_for_BO.append(language_utilities.get_language_from_code_iso639_3("aym"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("grn"):
            languages_for_BO.append(language_utilities.get_language_from_code_iso639_3("grn"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("que"):
            languages_for_BO.append(language_utilities.get_language_from_code_iso639_3("que"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_BO.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Bolivia',
            'Plurinational State of Bolivia',
            'BO',
            'BOL',
            flag_emoji='🇧🇴',
            languages=languages_for_BO,
            currencies=[Currency('BOB', 'Bolivian boliviano', 'Bs.')],
            country_code_iso3166_1_numeric='068',
            country_code_ioc='BOL',
            capitals=['Sucre'],
            region='Americas',
            subregion='South America',
            top_level_domains=['.bo'],
            calling_codes=['+591'],
            bordering_countries_iso3166_1_alpha_3=['ARG', 'BRA', 'CHL', 'PRY', 'PER'],
            area_in_square_kilometers=1098581.0,
            latitude=-17.0,
            longitude=-65.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Bolivian',
            demonym_in_english_male='Bolivian',
            alternative_spellings=['BO', 'Buliwya', 'Wuliwya', 'Bolivia, Plurinational State of', 'Plurinational State of Bolivia', 'Estado Plurinacional de Bolivia', 'Buliwya Mamallaqta', 'Wuliwya Suyu', 'Tetã Volívia'],
        ))
        
        languages_for_BA: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("bos"):
            languages_for_BA.append(language_utilities.get_language_from_code_iso639_3("bos"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("hrv"):
            languages_for_BA.append(language_utilities.get_language_from_code_iso639_3("hrv"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("srp"):
            languages_for_BA.append(language_utilities.get_language_from_code_iso639_3("srp"))
        result.append(Country(
            'Bosnia and Herzegovina',
            'Bosnia and Herzegovina',
            'BA',
            'BIH',
            flag_emoji='🇧🇦',
            languages=languages_for_BA,
            currencies=[Currency('BAM', 'Bosnia and Herzegovina convertible mark', 'KM')],
            country_code_iso3166_1_numeric='070',
            country_code_ioc='BIH',
            capitals=['Sarajevo'],
            region='Europe',
            subregion='Southeast Europe',
            top_level_domains=['.ba'],
            calling_codes=['+387'],
            bordering_countries_iso3166_1_alpha_3=['HRV', 'MNE', 'SRB'],
            area_in_square_kilometers=51209.0,
            latitude=44.0,
            longitude=18.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Bosnian, Herzegovinian',
            demonym_in_english_male='Bosnian, Herzegovinian',
            alternative_spellings=['BA', 'Bosnia-Herzegovina', 'Босна и Херцеговина'],
        ))
        
        languages_for_BW: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_BW.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tsn"):
            languages_for_BW.append(language_utilities.get_language_from_code_iso639_3("tsn"))
        result.append(Country(
            'Botswana',
            'Republic of Botswana',
            'BW',
            'BWA',
            flag_emoji='🇧🇼',
            languages=languages_for_BW,
            currencies=[Currency('BWP', 'Botswana pula', 'P')],
            country_code_iso3166_1_numeric='072',
            country_code_ioc='BOT',
            capitals=['Gaborone'],
            region='Africa',
            subregion='Southern Africa',
            top_level_domains=['.bw'],
            calling_codes=['+267'],
            bordering_countries_iso3166_1_alpha_3=['NAM', 'ZAF', 'ZMB', 'ZWE'],
            area_in_square_kilometers=582000.0,
            latitude=-22.0,
            longitude=24.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Motswana',
            demonym_in_english_male='Motswana',
            alternative_spellings=['BW', 'Republic of Botswana', 'Lefatshe la Botswana'],
        ))
        
        languages_for_BR: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("por"):
            languages_for_BR.append(language_utilities.get_language_from_code_iso639_3("por"))
        result.append(Country(
            'Brazil',
            'Federative Republic of Brazil',
            'BR',
            'BRA',
            flag_emoji='🇧🇷',
            languages=languages_for_BR,
            currencies=[Currency('BRL', 'Brazilian real', 'R$')],
            country_code_iso3166_1_numeric='076',
            country_code_ioc='BRA',
            capitals=['Brasília'],
            region='Americas',
            subregion='South America',
            top_level_domains=['.br'],
            calling_codes=['+55'],
            bordering_countries_iso3166_1_alpha_3=['ARG', 'BOL', 'COL', 'GUF', 'GUY', 'PRY', 'PER', 'SUR', 'URY', 'VEN'],
            area_in_square_kilometers=8515767.0,
            latitude=-10.0,
            longitude=-55.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Brazilian',
            demonym_in_english_male='Brazilian',
            alternative_spellings=['BR', 'Brasil', 'Federative Republic of Brazil', 'República Federativa do Brasil'],
        ))
        
        languages_for_BN: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("msa"):
            languages_for_BN.append(language_utilities.get_language_from_code_iso639_3("msa"))
        result.append(Country(
            'Brunei',
            'Nation of Brunei, Abode of Peace',
            'BN',
            'BRN',
            flag_emoji='🇧🇳',
            languages=languages_for_BN,
            currencies=[Currency('BND', 'Brunei dollar', '$'), Currency('SGD', 'Singapore dollar', '$')],
            country_code_iso3166_1_numeric='096',
            country_code_ioc='BRU',
            capitals=['Bandar Seri Begawan'],
            region='Asia',
            subregion='South-Eastern Asia',
            top_level_domains=['.bn'],
            calling_codes=['+673'],
            bordering_countries_iso3166_1_alpha_3=['MYS'],
            area_in_square_kilometers=5765.0,
            latitude=4.5,
            longitude=114.66666666,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Bruneian',
            demonym_in_english_male='Bruneian',
            alternative_spellings=['BN', 'Brunei Darussalam', 'Nation of Brunei', 'the Abode of Peace'],
        ))
        
        languages_for_BG: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("bul"):
            languages_for_BG.append(language_utilities.get_language_from_code_iso639_3("bul"))
        result.append(Country(
            'Bulgaria',
            'Republic of Bulgaria',
            'BG',
            'BGR',
            flag_emoji='🇧🇬',
            languages=languages_for_BG,
            currencies=[Currency('BGN', 'Bulgarian lev', 'лв')],
            country_code_iso3166_1_numeric='100',
            country_code_ioc='BUL',
            capitals=['Sofia'],
            region='Europe',
            subregion='Southeast Europe',
            top_level_domains=['.bg'],
            calling_codes=['+359'],
            bordering_countries_iso3166_1_alpha_3=['GRC', 'MKD', 'ROU', 'SRB', 'TUR'],
            area_in_square_kilometers=110879.0,
            latitude=43.0,
            longitude=25.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Bulgarian',
            demonym_in_english_male='Bulgarian',
            alternative_spellings=['BG', 'Republic of Bulgaria', 'Република България'],
        ))
        
        languages_for_BF: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_BF.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'Burkina Faso',
            'Burkina Faso',
            'BF',
            'BFA',
            flag_emoji='🇧🇫',
            languages=languages_for_BF,
            currencies=[Currency('XOF', 'West African CFA franc', 'Fr')],
            country_code_iso3166_1_numeric='854',
            country_code_ioc='BUR',
            capitals=['Ouagadougou'],
            region='Africa',
            subregion='Western Africa',
            top_level_domains=['.bf'],
            calling_codes=['+226'],
            bordering_countries_iso3166_1_alpha_3=['BEN', 'CIV', 'GHA', 'MLI', 'NER', 'TGO'],
            area_in_square_kilometers=272967.0,
            latitude=13.0,
            longitude=-2.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Burkinabe',
            demonym_in_english_male='Burkinabe',
            alternative_spellings=['BF'],
        ))
        
        languages_for_BI: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_BI.append(language_utilities.get_language_from_code_iso639_3("fra"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("run"):
            languages_for_BI.append(language_utilities.get_language_from_code_iso639_3("run"))
        result.append(Country(
            'Burundi',
            'Republic of Burundi',
            'BI',
            'BDI',
            flag_emoji='🇧🇮',
            languages=languages_for_BI,
            currencies=[Currency('BIF', 'Burundian franc', 'Fr')],
            country_code_iso3166_1_numeric='108',
            country_code_ioc='BDI',
            capitals=['Gitega'],
            region='Africa',
            subregion='Eastern Africa',
            top_level_domains=['.bi'],
            calling_codes=['+257'],
            bordering_countries_iso3166_1_alpha_3=['COD', 'RWA', 'TZA'],
            area_in_square_kilometers=27834.0,
            latitude=-3.5,
            longitude=30.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Burundian',
            demonym_in_english_male='Burundian',
            alternative_spellings=['BI', 'Republic of Burundi', "Republika y'Uburundi", 'République du Burundi'],
        ))
        
        languages_for_KH: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("khm"):
            languages_for_KH.append(language_utilities.get_language_from_code_iso639_3("khm"))
        result.append(Country(
            'Cambodia',
            'Kingdom of Cambodia',
            'KH',
            'KHM',
            flag_emoji='🇰🇭',
            languages=languages_for_KH,
            currencies=[Currency('KHR', 'Cambodian riel', '៛'), Currency('USD', 'United States dollar', '$')],
            country_code_iso3166_1_numeric='116',
            country_code_ioc='CAM',
            capitals=['Phnom Penh'],
            region='Asia',
            subregion='South-Eastern Asia',
            top_level_domains=['.kh'],
            calling_codes=['+855'],
            bordering_countries_iso3166_1_alpha_3=['LAO', 'THA', 'VNM'],
            area_in_square_kilometers=181035.0,
            latitude=13.0,
            longitude=105.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Cambodian',
            demonym_in_english_male='Cambodian',
            alternative_spellings=['KH', 'Kingdom of Cambodia'],
        ))
        
        languages_for_CM: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_CM.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_CM.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'Cameroon',
            'Republic of Cameroon',
            'CM',
            'CMR',
            flag_emoji='🇨🇲',
            languages=languages_for_CM,
            currencies=[Currency('XAF', 'Central African CFA franc', 'Fr')],
            country_code_iso3166_1_numeric='120',
            country_code_ioc='CMR',
            capitals=['Yaoundé'],
            region='Africa',
            subregion='Middle Africa',
            top_level_domains=['.cm'],
            calling_codes=['+237'],
            bordering_countries_iso3166_1_alpha_3=['CAF', 'TCD', 'COG', 'GNQ', 'GAB', 'NGA'],
            area_in_square_kilometers=475442.0,
            latitude=6.0,
            longitude=12.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Cameroonian',
            demonym_in_english_male='Cameroonian',
            alternative_spellings=['CM', 'Republic of Cameroon', 'République du Cameroun'],
        ))
        
        languages_for_CA: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_CA.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_CA.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'Canada',
            'Canada',
            'CA',
            'CAN',
            flag_emoji='🇨🇦',
            languages=languages_for_CA,
            currencies=[Currency('CAD', 'Canadian dollar', '$')],
            country_code_iso3166_1_numeric='124',
            country_code_ioc='CAN',
            capitals=['Ottawa'],
            region='Americas',
            subregion='North America',
            top_level_domains=['.ca'],
            calling_codes=[
                '+1204', '+1226', '+1236', '+1249', '+1250', '+1263', '+1289', '+1306', '+1343', '+1354', '+1365', '+1367', '+1368', '+1382', '+1387', '+1403', '+1416', '+1418', '+1428', '+1431',
                '+1437', '+1438', '+1450', '+1468', '+1474', '+1506', '+1514', '+1519', '+1548', '+1579', '+1581', '+1584', '+1587', '+1600', '+1604', '+1613', '+1622', '+1633', '+1639', '+1644',
                '+1647', '+1655', '+1672', '+1677', '+1683', '+1688', '+1705', '+1709', '+1742', '+1753', '+1778', '+1780', '+1782', '+1807', '+1819', '+1825', '+1867', '+1873', '+1879', '+1902',
                '+1905', '+1942',
            ],
            bordering_countries_iso3166_1_alpha_3=['USA'],
            area_in_square_kilometers=9984670.0,
            latitude=60.0,
            longitude=-95.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Canadian',
            demonym_in_english_male='Canadian',
            alternative_spellings=['CA'],
        ))
        
        languages_for_CV: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("por"):
            languages_for_CV.append(language_utilities.get_language_from_code_iso639_3("por"))
        result.append(Country(
            'Cape Verde',
            'Republic of Cabo Verde',
            'CV',
            'CPV',
            flag_emoji='🇨🇻',
            languages=languages_for_CV,
            currencies=[Currency('CVE', 'Cape Verdean escudo', 'Esc')],
            country_code_iso3166_1_numeric='132',
            country_code_ioc='CPV',
            capitals=['Praia'],
            region='Africa',
            subregion='Western Africa',
            top_level_domains=['.cv'],
            calling_codes=['+238'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=4033.0,
            latitude=16.0,
            longitude=-24.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Cape Verdian',
            demonym_in_english_male='Cape Verdian',
            alternative_spellings=['CV', 'Republic of Cabo Verde', 'República de Cabo Verde'],
        ))
        
        languages_for_CF: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_CF.append(language_utilities.get_language_from_code_iso639_3("fra"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("sag"):
            languages_for_CF.append(language_utilities.get_language_from_code_iso639_3("sag"))
        result.append(Country(
            'Central African Republic',
            'Central African Republic',
            'CF',
            'CAF',
            flag_emoji='🇨🇫',
            languages=languages_for_CF,
            currencies=[Currency('XAF', 'Central African CFA franc', 'Fr')],
            country_code_iso3166_1_numeric='140',
            country_code_ioc='CAF',
            capitals=['Bangui'],
            region='Africa',
            subregion='Middle Africa',
            top_level_domains=['.cf'],
            calling_codes=['+236'],
            bordering_countries_iso3166_1_alpha_3=['CMR', 'TCD', 'COD', 'COG', 'SSD', 'SDN'],
            area_in_square_kilometers=622984.0,
            latitude=7.0,
            longitude=21.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Central African',
            demonym_in_english_male='Central African',
            alternative_spellings=['CF', 'Central African Republic', 'République centrafricaine'],
        ))
        
        languages_for_TD: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_TD.append(language_utilities.get_language_from_code_iso639_3("ara"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_TD.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'Chad',
            'Republic of Chad',
            'TD',
            'TCD',
            flag_emoji='🇹🇩',
            languages=languages_for_TD,
            currencies=[Currency('XAF', 'Central African CFA franc', 'Fr')],
            country_code_iso3166_1_numeric='148',
            country_code_ioc='CHA',
            capitals=["N'Djamena"],
            region='Africa',
            subregion='Middle Africa',
            top_level_domains=['.td'],
            calling_codes=['+235'],
            bordering_countries_iso3166_1_alpha_3=['CMR', 'CAF', 'LBY', 'NER', 'NGA', 'SDN'],
            area_in_square_kilometers=1284000.0,
            latitude=15.0,
            longitude=19.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Chadian',
            demonym_in_english_male='Chadian',
            alternative_spellings=['TD', 'Tchad', 'Republic of Chad', 'République du Tchad'],
        ))
        
        languages_for_CL: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_CL.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Chile',
            'Republic of Chile',
            'CL',
            'CHL',
            flag_emoji='🇨🇱',
            languages=languages_for_CL,
            currencies=[Currency('CLP', 'Chilean peso', '$')],
            country_code_iso3166_1_numeric='152',
            country_code_ioc='CHI',
            capitals=['Santiago'],
            region='Americas',
            subregion='South America',
            top_level_domains=['.cl'],
            calling_codes=['+56'],
            bordering_countries_iso3166_1_alpha_3=['ARG', 'BOL', 'PER'],
            area_in_square_kilometers=756102.0,
            latitude=-30.0,
            longitude=-71.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Chilean',
            demonym_in_english_male='Chilean',
            alternative_spellings=['CL', 'Republic of Chile', 'República de Chile'],
        ))
        
        languages_for_CN: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("zho"):
            languages_for_CN.append(language_utilities.get_language_from_code_iso639_3("zho"))
        result.append(Country(
            'China',
            "People's Republic of China",
            'CN',
            'CHN',
            flag_emoji='🇨🇳',
            languages=languages_for_CN,
            currencies=[Currency('CNY', 'Chinese yuan', '¥')],
            country_code_iso3166_1_numeric='156',
            country_code_ioc='CHN',
            capitals=['Beijing'],
            region='Asia',
            subregion='Eastern Asia',
            top_level_domains=['.cn', '.中国', '.中國', '.公司', '.网络'],
            calling_codes=['+86'],
            bordering_countries_iso3166_1_alpha_3=['AFG', 'BTN', 'MMR', 'HKG', 'IND', 'KAZ', 'NPL', 'PRK', 'KGZ', 'LAO', 'MAC', 'MNG', 'PAK', 'RUS', 'TJK', 'VNM'],
            area_in_square_kilometers=9706961.0,
            latitude=35.0,
            longitude=105.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Chinese',
            demonym_in_english_male='Chinese',
            alternative_spellings=['CN', 'Zhōngguó', 'Zhongguo', 'Zhonghua', "People's Republic of China", '中华人民共和国', 'Zhōnghuá Rénmín Gònghéguó'],
        ))
        
        languages_for_CO: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_CO.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Colombia',
            'Republic of Colombia',
            'CO',
            'COL',
            flag_emoji='🇨🇴',
            languages=languages_for_CO,
            currencies=[Currency('COP', 'Colombian peso', '$')],
            country_code_iso3166_1_numeric='170',
            country_code_ioc='COL',
            capitals=['Bogotá'],
            region='Americas',
            subregion='South America',
            top_level_domains=['.co'],
            calling_codes=['+57'],
            bordering_countries_iso3166_1_alpha_3=['BRA', 'ECU', 'PAN', 'PER', 'VEN'],
            area_in_square_kilometers=1141748.0,
            latitude=4.0,
            longitude=-72.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Colombian',
            demonym_in_english_male='Colombian',
            alternative_spellings=['CO', 'Republic of Colombia', 'República de Colombia'],
        ))
        
        languages_for_KM: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_KM.append(language_utilities.get_language_from_code_iso639_3("ara"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_KM.append(language_utilities.get_language_from_code_iso639_3("fra"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("zdj"):
            languages_for_KM.append(language_utilities.get_language_from_code_iso639_3("zdj"))
        result.append(Country(
            'Comoros',
            'Union of the Comoros',
            'KM',
            'COM',
            flag_emoji='🇰🇲',
            languages=languages_for_KM,
            currencies=[Currency('KMF', 'Comorian franc', 'Fr')],
            country_code_iso3166_1_numeric='174',
            country_code_ioc='COM',
            capitals=['Moroni'],
            region='Africa',
            subregion='Eastern Africa',
            top_level_domains=['.km'],
            calling_codes=['+269'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=1862.0,
            latitude=-12.16666666,
            longitude=44.25,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Comoran',
            demonym_in_english_male='Comoran',
            alternative_spellings=['KM', 'Union of the Comoros', 'Union des Comores', 'Udzima wa Komori', 'al-Ittiḥād al-Qumurī'],
        ))
        
        languages_for_CG: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_CG.append(language_utilities.get_language_from_code_iso639_3("fra"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("kon"):
            languages_for_CG.append(language_utilities.get_language_from_code_iso639_3("kon"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("lin"):
            languages_for_CG.append(language_utilities.get_language_from_code_iso639_3("lin"))
        result.append(Country(
            'Congo',
            'Republic of the Congo',
            'CG',
            'COG',
            flag_emoji='🇨🇬',
            languages=languages_for_CG,
            currencies=[Currency('XAF', 'Central African CFA franc', 'Fr')],
            country_code_iso3166_1_numeric='178',
            country_code_ioc='CGO',
            capitals=['Brazzaville'],
            region='Africa',
            subregion='Middle Africa',
            top_level_domains=['.cg'],
            calling_codes=['+242'],
            bordering_countries_iso3166_1_alpha_3=['AGO', 'CMR', 'CAF', 'COD', 'GAB'],
            area_in_square_kilometers=342000.0,
            latitude=-1.0,
            longitude=15.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Congolese',
            demonym_in_english_male='Congolese',
            alternative_spellings=['CG', 'Congo', 'Congo-Brazzaville'],
        ))
        
        languages_for_CR: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_CR.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Costa Rica',
            'Republic of Costa Rica',
            'CR',
            'CRI',
            flag_emoji='🇨🇷',
            languages=languages_for_CR,
            currencies=[Currency('CRC', 'Costa Rican colón', '₡')],
            country_code_iso3166_1_numeric='188',
            country_code_ioc='CRC',
            capitals=['San José'],
            region='Americas',
            subregion='Central America',
            top_level_domains=['.cr'],
            calling_codes=['+506'],
            bordering_countries_iso3166_1_alpha_3=['NIC', 'PAN'],
            area_in_square_kilometers=51100.0,
            latitude=10.0,
            longitude=-84.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Costa Rican',
            demonym_in_english_male='Costa Rican',
            alternative_spellings=['CR', 'Republic of Costa Rica', 'República de Costa Rica'],
        ))
        
        languages_for_HR: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("hrv"):
            languages_for_HR.append(language_utilities.get_language_from_code_iso639_3("hrv"))
        result.append(Country(
            'Croatia',
            'Republic of Croatia',
            'HR',
            'HRV',
            flag_emoji='🇭🇷',
            languages=languages_for_HR,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='191',
            country_code_ioc='CRO',
            capitals=['Zagreb'],
            region='Europe',
            subregion='Southeast Europe',
            top_level_domains=['.hr'],
            calling_codes=['+385'],
            bordering_countries_iso3166_1_alpha_3=['BIH', 'HUN', 'MNE', 'SRB', 'SVN'],
            area_in_square_kilometers=56594.0,
            latitude=45.16666666,
            longitude=15.5,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Croatian',
            demonym_in_english_male='Croatian',
            alternative_spellings=['HR', 'Hrvatska', 'Republic of Croatia', 'Republika Hrvatska'],
        ))
        
        languages_for_CU: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_CU.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Cuba',
            'Republic of Cuba',
            'CU',
            'CUB',
            flag_emoji='🇨🇺',
            languages=languages_for_CU,
            currencies=[Currency('CUC', 'Cuban convertible peso', '$'), Currency('CUP', 'Cuban peso', '$')],
            country_code_iso3166_1_numeric='192',
            country_code_ioc='CUB',
            capitals=['Havana'],
            region='Americas',
            subregion='Caribbean',
            top_level_domains=['.cu'],
            calling_codes=['+53'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=109884.0,
            latitude=21.5,
            longitude=-80.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Cuban',
            demonym_in_english_male='Cuban',
            alternative_spellings=['CU', 'Republic of Cuba', 'República de Cuba'],
        ))
        
        languages_for_CY: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ell"):
            languages_for_CY.append(language_utilities.get_language_from_code_iso639_3("ell"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tur"):
            languages_for_CY.append(language_utilities.get_language_from_code_iso639_3("tur"))
        result.append(Country(
            'Cyprus',
            'Republic of Cyprus',
            'CY',
            'CYP',
            flag_emoji='🇨🇾',
            languages=languages_for_CY,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='196',
            country_code_ioc='CYP',
            capitals=['Nicosia'],
            region='Europe',
            subregion='Southern Europe',
            top_level_domains=['.cy'],
            calling_codes=['+357'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=9251.0,
            latitude=35.0,
            longitude=33.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Cypriot',
            demonym_in_english_male='Cypriot',
            alternative_spellings=['CY', 'Kýpros', 'Kıbrıs', 'Republic of Cyprus', 'Κυπριακή Δημοκρατία', 'Kıbrıs Cumhuriyeti'],
        ))
        
        languages_for_CZ: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ces"):
            languages_for_CZ.append(language_utilities.get_language_from_code_iso639_3("ces"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("slk"):
            languages_for_CZ.append(language_utilities.get_language_from_code_iso639_3("slk"))
        result.append(Country(
            'Czechia',
            'Czech Republic',
            'CZ',
            'CZE',
            flag_emoji='🇨🇿',
            languages=languages_for_CZ,
            currencies=[Currency('CZK', 'Czech koruna', 'Kč')],
            country_code_iso3166_1_numeric='203',
            country_code_ioc='CZE',
            capitals=['Prague'],
            region='Europe',
            subregion='Central Europe',
            top_level_domains=['.cz'],
            calling_codes=['+420'],
            bordering_countries_iso3166_1_alpha_3=['AUT', 'DEU', 'POL', 'SVK'],
            area_in_square_kilometers=78865.0,
            latitude=49.75,
            longitude=15.5,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Czech',
            demonym_in_english_male='Czech',
            alternative_spellings=['CZ', 'Česká republika', 'Česko'],
        ))
        
        languages_for_CD: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_CD.append(language_utilities.get_language_from_code_iso639_3("fra"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("kon"):
            languages_for_CD.append(language_utilities.get_language_from_code_iso639_3("kon"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("lin"):
            languages_for_CD.append(language_utilities.get_language_from_code_iso639_3("lin"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("lua"):
            languages_for_CD.append(language_utilities.get_language_from_code_iso639_3("lua"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("swa"):
            languages_for_CD.append(language_utilities.get_language_from_code_iso639_3("swa"))
        result.append(Country(
            'DR Congo',
            'Democratic Republic of the Congo',
            'CD',
            'COD',
            flag_emoji='🇨🇩',
            languages=languages_for_CD,
            currencies=[Currency('CDF', 'Congolese franc', 'FC')],
            country_code_iso3166_1_numeric='180',
            country_code_ioc='COD',
            capitals=['Kinshasa'],
            region='Africa',
            subregion='Middle Africa',
            top_level_domains=['.cd'],
            calling_codes=['+243'],
            bordering_countries_iso3166_1_alpha_3=['AGO', 'BDI', 'CAF', 'COG', 'RWA', 'SSD', 'TZA', 'UGA', 'ZMB'],
            area_in_square_kilometers=2344858.0,
            latitude=0.0,
            longitude=25.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Congolese',
            demonym_in_english_male='Congolese',
            alternative_spellings=['CD', 'DR Congo', 'Congo-Kinshasa', 'Congo, the Democratic Republic of the', 'Democratic Republic of Congo', 'DRC'],
        ))
        
        languages_for_DK: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("dan"):
            languages_for_DK.append(language_utilities.get_language_from_code_iso639_3("dan"))
        result.append(Country(
            'Denmark',
            'Kingdom of Denmark',
            'DK',
            'DNK',
            flag_emoji='🇩🇰',
            languages=languages_for_DK,
            currencies=[Currency('DKK', 'Danish krone', 'kr')],
            country_code_iso3166_1_numeric='208',
            country_code_ioc='DEN',
            capitals=['Copenhagen'],
            region='Europe',
            subregion='Northern Europe',
            top_level_domains=['.dk'],
            calling_codes=['+45'],
            bordering_countries_iso3166_1_alpha_3=['DEU'],
            area_in_square_kilometers=43094.0,
            latitude=56.0,
            longitude=10.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Danish',
            demonym_in_english_male='Danish',
            alternative_spellings=['DK', 'Danmark', 'Kingdom of Denmark', 'Kongeriget Danmark'],
        ))
        
        languages_for_DJ: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_DJ.append(language_utilities.get_language_from_code_iso639_3("ara"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_DJ.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'Djibouti',
            'Republic of Djibouti',
            'DJ',
            'DJI',
            flag_emoji='🇩🇯',
            languages=languages_for_DJ,
            currencies=[Currency('DJF', 'Djiboutian franc', 'Fr')],
            country_code_iso3166_1_numeric='262',
            country_code_ioc='DJI',
            capitals=['Djibouti'],
            region='Africa',
            subregion='Eastern Africa',
            top_level_domains=['.dj'],
            calling_codes=['+253'],
            bordering_countries_iso3166_1_alpha_3=['ERI', 'ETH', 'SOM'],
            area_in_square_kilometers=23200.0,
            latitude=11.5,
            longitude=43.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Djibouti',
            demonym_in_english_male='Djibouti',
            alternative_spellings=['DJ', 'Jabuuti', 'Gabuuti', 'Republic of Djibouti', 'République de Djibouti', 'Gabuutih Ummuuno', 'Jamhuuriyadda Jabuuti'],
        ))
        
        languages_for_DM: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_DM.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Dominica',
            'Commonwealth of Dominica',
            'DM',
            'DMA',
            flag_emoji='🇩🇲',
            languages=languages_for_DM,
            currencies=[Currency('XCD', 'Eastern Caribbean dollar', '$')],
            country_code_iso3166_1_numeric='212',
            country_code_ioc='DMA',
            capitals=['Roseau'],
            region='Americas',
            subregion='Caribbean',
            top_level_domains=['.dm'],
            calling_codes=['+1767'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=751.0,
            latitude=15.41666666,
            longitude=-61.33333333,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Dominican',
            demonym_in_english_male='Dominican',
            alternative_spellings=['DM', 'Dominique', 'Wai‘tu kubuli', 'Commonwealth of Dominica'],
        ))
        
        languages_for_DO: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_DO.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Dominican Republic',
            'Dominican Republic',
            'DO',
            'DOM',
            flag_emoji='🇩🇴',
            languages=languages_for_DO,
            currencies=[Currency('DOP', 'Dominican peso', '$')],
            country_code_iso3166_1_numeric='214',
            country_code_ioc='DOM',
            capitals=['Santo Domingo'],
            region='Americas',
            subregion='Caribbean',
            top_level_domains=['.do'],
            calling_codes=['+1809', '+1829', '+1849'],
            bordering_countries_iso3166_1_alpha_3=['HTI'],
            area_in_square_kilometers=48671.0,
            latitude=19.0,
            longitude=-70.66666666,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Dominican',
            demonym_in_english_male='Dominican',
            alternative_spellings=['DO'],
        ))
        
        languages_for_EC: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_EC.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Ecuador',
            'Republic of Ecuador',
            'EC',
            'ECU',
            flag_emoji='🇪🇨',
            languages=languages_for_EC,
            currencies=[Currency('USD', 'United States dollar', '$')],
            country_code_iso3166_1_numeric='218',
            country_code_ioc='ECU',
            capitals=['Quito'],
            region='Americas',
            subregion='South America',
            top_level_domains=['.ec'],
            calling_codes=['+593'],
            bordering_countries_iso3166_1_alpha_3=['COL', 'PER'],
            area_in_square_kilometers=276841.0,
            latitude=-2.0,
            longitude=-77.5,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Ecuadorean',
            demonym_in_english_male='Ecuadorean',
            alternative_spellings=['EC', 'Republic of Ecuador', 'República del Ecuador'],
        ))
        
        languages_for_EG: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_EG.append(language_utilities.get_language_from_code_iso639_3("ara"))
        result.append(Country(
            'Egypt',
            'Arab Republic of Egypt',
            'EG',
            'EGY',
            flag_emoji='🇪🇬',
            languages=languages_for_EG,
            currencies=[Currency('EGP', 'Egyptian pound', '£')],
            country_code_iso3166_1_numeric='818',
            country_code_ioc='EGY',
            capitals=['Cairo'],
            region='Africa',
            subregion='Northern Africa',
            top_level_domains=['.eg', '.مصر'],
            calling_codes=['+20'],
            bordering_countries_iso3166_1_alpha_3=['ISR', 'LBY', 'PSE', 'SDN'],
            area_in_square_kilometers=1002450.0,
            latitude=27.0,
            longitude=30.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Egyptian',
            demonym_in_english_male='Egyptian',
            alternative_spellings=['EG', 'Arab Republic of Egypt'],
        ))
        
        languages_for_SV: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_SV.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'El Salvador',
            'Republic of El Salvador',
            'SV',
            'SLV',
            flag_emoji='🇸🇻',
            languages=languages_for_SV,
            currencies=[Currency('USD', 'United States dollar', '$')],
            country_code_iso3166_1_numeric='222',
            country_code_ioc='ESA',
            capitals=['San Salvador'],
            region='Americas',
            subregion='Central America',
            top_level_domains=['.sv'],
            calling_codes=['+503'],
            bordering_countries_iso3166_1_alpha_3=['GTM', 'HND'],
            area_in_square_kilometers=21041.0,
            latitude=13.83333333,
            longitude=-88.91666666,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Salvadoran',
            demonym_in_english_male='Salvadoran',
            alternative_spellings=['SV', 'Republic of El Salvador', 'República de El Salvador'],
        ))
        
        languages_for_GQ: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_GQ.append(language_utilities.get_language_from_code_iso639_3("fra"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("por"):
            languages_for_GQ.append(language_utilities.get_language_from_code_iso639_3("por"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_GQ.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Equatorial Guinea',
            'Republic of Equatorial Guinea',
            'GQ',
            'GNQ',
            flag_emoji='🇬🇶',
            languages=languages_for_GQ,
            currencies=[Currency('XAF', 'Central African CFA franc', 'Fr')],
            country_code_iso3166_1_numeric='226',
            country_code_ioc='GEQ',
            capitals=['Malabo'],
            region='Africa',
            subregion='Middle Africa',
            top_level_domains=['.gq'],
            calling_codes=['+240'],
            bordering_countries_iso3166_1_alpha_3=['CMR', 'GAB'],
            area_in_square_kilometers=28051.0,
            latitude=2.0,
            longitude=10.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Equatorial Guinean',
            demonym_in_english_male='Equatorial Guinean',
            alternative_spellings=['GQ', 'Republic of Equatorial Guinea', 'República de Guinea Ecuatorial', 'République de Guinée équatoriale', 'República da Guiné Equatorial'],
        ))
        
        languages_for_ER: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_ER.append(language_utilities.get_language_from_code_iso639_3("ara"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_ER.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tir"):
            languages_for_ER.append(language_utilities.get_language_from_code_iso639_3("tir"))
        result.append(Country(
            'Eritrea',
            'State of Eritrea',
            'ER',
            'ERI',
            flag_emoji='🇪🇷',
            languages=languages_for_ER,
            currencies=[Currency('ERN', 'Eritrean nakfa', 'Nfk')],
            country_code_iso3166_1_numeric='232',
            country_code_ioc='ERI',
            capitals=['Asmara'],
            region='Africa',
            subregion='Eastern Africa',
            top_level_domains=['.er'],
            calling_codes=['+291'],
            bordering_countries_iso3166_1_alpha_3=['DJI', 'ETH', 'SDN'],
            area_in_square_kilometers=117600.0,
            latitude=15.0,
            longitude=39.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Eritrean',
            demonym_in_english_male='Eritrean',
            alternative_spellings=['ER', 'State of Eritrea', 'ሃገረ ኤርትራ', 'Dawlat Iritriyá', 'ʾErtrā', 'Iritriyā'],
        ))
        
        languages_for_EE: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("est"):
            languages_for_EE.append(language_utilities.get_language_from_code_iso639_3("est"))
        result.append(Country(
            'Estonia',
            'Republic of Estonia',
            'EE',
            'EST',
            flag_emoji='🇪🇪',
            languages=languages_for_EE,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='233',
            country_code_ioc='EST',
            capitals=['Tallinn'],
            region='Europe',
            subregion='Northern Europe',
            top_level_domains=['.ee'],
            calling_codes=['+372'],
            bordering_countries_iso3166_1_alpha_3=['LVA', 'RUS'],
            area_in_square_kilometers=45227.0,
            latitude=59.0,
            longitude=26.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Estonian',
            demonym_in_english_male='Estonian',
            alternative_spellings=['EE', 'Eesti', 'Republic of Estonia', 'Eesti Vabariik'],
        ))
        
        languages_for_SZ: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_SZ.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ssw"):
            languages_for_SZ.append(language_utilities.get_language_from_code_iso639_3("ssw"))
        result.append(Country(
            'Eswatini',
            'Kingdom of Eswatini',
            'SZ',
            'SWZ',
            flag_emoji='🇸🇿',
            languages=languages_for_SZ,
            currencies=[Currency('SZL', 'Swazi lilangeni', 'L'), Currency('ZAR', 'South African rand', 'R')],
            country_code_iso3166_1_numeric='748',
            country_code_ioc='SWZ',
            capitals=['Lobamba'],
            region='Africa',
            subregion='Southern Africa',
            top_level_domains=['.sz'],
            calling_codes=['+268'],
            bordering_countries_iso3166_1_alpha_3=['MOZ', 'ZAF'],
            area_in_square_kilometers=17364.0,
            latitude=-26.5,
            longitude=31.5,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Swazi',
            demonym_in_english_male='Swazi',
            alternative_spellings=['SZ', 'Swaziland', 'weSwatini', 'Swatini', 'Ngwane', 'Kingdom of Eswatini', 'Umbuso weSwatini'],
        ))
        
        languages_for_ET: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("amh"):
            languages_for_ET.append(language_utilities.get_language_from_code_iso639_3("amh"))
        result.append(Country(
            'Ethiopia',
            'Federal Democratic Republic of Ethiopia',
            'ET',
            'ETH',
            flag_emoji='🇪🇹',
            languages=languages_for_ET,
            currencies=[Currency('ETB', 'Ethiopian birr', 'Br')],
            country_code_iso3166_1_numeric='231',
            country_code_ioc='ETH',
            capitals=['Addis Ababa'],
            region='Africa',
            subregion='Eastern Africa',
            top_level_domains=['.et'],
            calling_codes=['+251'],
            bordering_countries_iso3166_1_alpha_3=['DJI', 'ERI', 'KEN', 'SOM', 'SSD', 'SDN'],
            area_in_square_kilometers=1104300.0,
            latitude=8.0,
            longitude=38.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Ethiopian',
            demonym_in_english_male='Ethiopian',
            alternative_spellings=['ET', 'ʾĪtyōṗṗyā', 'Federal Democratic Republic of Ethiopia', 'የኢትዮጵያ ፌዴራላዊ ዲሞክራሲያዊ ሪፐብሊክ'],
        ))
        
        languages_for_FJ: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_FJ.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fij"):
            languages_for_FJ.append(language_utilities.get_language_from_code_iso639_3("fij"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("hif"):
            languages_for_FJ.append(language_utilities.get_language_from_code_iso639_3("hif"))
        result.append(Country(
            'Fiji',
            'Republic of Fiji',
            'FJ',
            'FJI',
            flag_emoji='🇫🇯',
            languages=languages_for_FJ,
            currencies=[Currency('FJD', 'Fijian dollar', '$')],
            country_code_iso3166_1_numeric='242',
            country_code_ioc='FIJ',
            capitals=['Suva'],
            region='Oceania',
            subregion='Melanesia',
            top_level_domains=['.fj'],
            calling_codes=['+679'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=18272.0,
            latitude=-18.0,
            longitude=175.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Fijian',
            demonym_in_english_male='Fijian',
            alternative_spellings=['FJ', 'Viti', 'Republic of Fiji', 'Matanitu ko Viti', 'Fijī Gaṇarājya'],
        ))
        
        languages_for_FI: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fin"):
            languages_for_FI.append(language_utilities.get_language_from_code_iso639_3("fin"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("swe"):
            languages_for_FI.append(language_utilities.get_language_from_code_iso639_3("swe"))
        result.append(Country(
            'Finland',
            'Republic of Finland',
            'FI',
            'FIN',
            flag_emoji='🇫🇮',
            languages=languages_for_FI,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='246',
            country_code_ioc='FIN',
            capitals=['Helsinki'],
            region='Europe',
            subregion='Northern Europe',
            top_level_domains=['.fi'],
            calling_codes=['+358'],
            bordering_countries_iso3166_1_alpha_3=['NOR', 'SWE', 'RUS'],
            area_in_square_kilometers=338424.0,
            latitude=64.0,
            longitude=26.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Finnish',
            demonym_in_english_male='Finnish',
            alternative_spellings=['FI', 'Suomi', 'Republic of Finland', 'Suomen tasavalta', 'Republiken Finland'],
        ))
        
        languages_for_FR: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_FR.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'France',
            'French Republic',
            'FR',
            'FRA',
            flag_emoji='🇫🇷',
            languages=languages_for_FR,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='250',
            country_code_ioc='FRA',
            capitals=['Paris'],
            region='Europe',
            subregion='Western Europe',
            top_level_domains=['.fr'],
            calling_codes=['+33'],
            bordering_countries_iso3166_1_alpha_3=['AND', 'BEL', 'DEU', 'ITA', 'LUX', 'MCO', 'ESP', 'CHE'],
            area_in_square_kilometers=551695.0,
            latitude=46.0,
            longitude=2.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='French',
            demonym_in_english_male='French',
            alternative_spellings=['FR', 'French Republic', 'République française'],
        ))
        
        languages_for_GA: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_GA.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'Gabon',
            'Gabonese Republic',
            'GA',
            'GAB',
            flag_emoji='🇬🇦',
            languages=languages_for_GA,
            currencies=[Currency('XAF', 'Central African CFA franc', 'Fr')],
            country_code_iso3166_1_numeric='266',
            country_code_ioc='GAB',
            capitals=['Libreville'],
            region='Africa',
            subregion='Middle Africa',
            top_level_domains=['.ga'],
            calling_codes=['+241'],
            bordering_countries_iso3166_1_alpha_3=['CMR', 'COG', 'GNQ'],
            area_in_square_kilometers=267668.0,
            latitude=-1.0,
            longitude=11.75,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Gabonese',
            demonym_in_english_male='Gabonese',
            alternative_spellings=['GA', 'Gabonese Republic', 'République Gabonaise'],
        ))
        
        languages_for_GM: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_GM.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Gambia',
            'Republic of the Gambia',
            'GM',
            'GMB',
            flag_emoji='🇬🇲',
            languages=languages_for_GM,
            currencies=[Currency('GMD', 'dalasi', 'D')],
            country_code_iso3166_1_numeric='270',
            country_code_ioc='GAM',
            capitals=['Banjul'],
            region='Africa',
            subregion='Western Africa',
            top_level_domains=['.gm'],
            calling_codes=['+220'],
            bordering_countries_iso3166_1_alpha_3=['SEN'],
            area_in_square_kilometers=10689.0,
            latitude=13.46666666,
            longitude=-16.56666666,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Gambian',
            demonym_in_english_male='Gambian',
            alternative_spellings=['GM', 'Republic of the Gambia'],
        ))
        
        languages_for_GE: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("kat"):
            languages_for_GE.append(language_utilities.get_language_from_code_iso639_3("kat"))
        result.append(Country(
            'Georgia',
            'Georgia',
            'GE',
            'GEO',
            flag_emoji='🇬🇪',
            languages=languages_for_GE,
            currencies=[Currency('GEL', 'lari', '₾')],
            country_code_iso3166_1_numeric='268',
            country_code_ioc='GEO',
            capitals=['Tbilisi'],
            region='Asia',
            subregion='Western Asia',
            top_level_domains=['.ge'],
            calling_codes=['+995'],
            bordering_countries_iso3166_1_alpha_3=['ARM', 'AZE', 'RUS', 'TUR'],
            area_in_square_kilometers=69700.0,
            latitude=42.0,
            longitude=43.5,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Georgian',
            demonym_in_english_male='Georgian',
            alternative_spellings=['GE', 'Sakartvelo'],
        ))
        
        languages_for_DE: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("deu"):
            languages_for_DE.append(language_utilities.get_language_from_code_iso639_3("deu"))
        result.append(Country(
            'Germany',
            'Federal Republic of Germany',
            'DE',
            'DEU',
            flag_emoji='🇩🇪',
            languages=languages_for_DE,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='276',
            country_code_ioc='GER',
            capitals=['Berlin'],
            region='Europe',
            subregion='Western Europe',
            top_level_domains=['.de'],
            calling_codes=['+49'],
            bordering_countries_iso3166_1_alpha_3=['AUT', 'BEL', 'CZE', 'DNK', 'FRA', 'LUX', 'NLD', 'POL', 'CHE'],
            area_in_square_kilometers=357114.0,
            latitude=51.0,
            longitude=9.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='German',
            demonym_in_english_male='German',
            alternative_spellings=['DE', 'Federal Republic of Germany', 'Bundesrepublik Deutschland'],
        ))
        
        languages_for_GH: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_GH.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Ghana',
            'Republic of Ghana',
            'GH',
            'GHA',
            flag_emoji='🇬🇭',
            languages=languages_for_GH,
            currencies=[Currency('GHS', 'Ghanaian cedi', '₵')],
            country_code_iso3166_1_numeric='288',
            country_code_ioc='GHA',
            capitals=['Accra'],
            region='Africa',
            subregion='Western Africa',
            top_level_domains=['.gh'],
            calling_codes=['+233'],
            bordering_countries_iso3166_1_alpha_3=['BFA', 'CIV', 'TGO'],
            area_in_square_kilometers=238533.0,
            latitude=8.0,
            longitude=-2.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Ghanaian',
            demonym_in_english_male='Ghanaian',
            alternative_spellings=['GH'],
        ))
        
        languages_for_GR: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ell"):
            languages_for_GR.append(language_utilities.get_language_from_code_iso639_3("ell"))
        result.append(Country(
            'Greece',
            'Hellenic Republic',
            'GR',
            'GRC',
            flag_emoji='🇬🇷',
            languages=languages_for_GR,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='300',
            country_code_ioc='GRE',
            capitals=['Athens'],
            region='Europe',
            subregion='Southern Europe',
            top_level_domains=['.gr'],
            calling_codes=['+30'],
            bordering_countries_iso3166_1_alpha_3=['ALB', 'BGR', 'TUR', 'MKD'],
            area_in_square_kilometers=131990.0,
            latitude=39.0,
            longitude=22.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Greek',
            demonym_in_english_male='Greek',
            alternative_spellings=['GR', 'Elláda', 'Hellenic Republic', 'Ελληνική Δημοκρατία'],
        ))
        
        languages_for_GD: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_GD.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Grenada',
            'Grenada',
            'GD',
            'GRD',
            flag_emoji='🇬🇩',
            languages=languages_for_GD,
            currencies=[Currency('XCD', 'Eastern Caribbean dollar', '$')],
            country_code_iso3166_1_numeric='308',
            country_code_ioc='GRN',
            capitals=["St. George's"],
            region='Americas',
            subregion='Caribbean',
            top_level_domains=['.gd'],
            calling_codes=['+1473'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=344.0,
            latitude=12.11666666,
            longitude=-61.66666666,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Grenadian',
            demonym_in_english_male='Grenadian',
            alternative_spellings=['GD'],
        ))
        
        languages_for_GT: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_GT.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Guatemala',
            'Republic of Guatemala',
            'GT',
            'GTM',
            flag_emoji='🇬🇹',
            languages=languages_for_GT,
            currencies=[Currency('GTQ', 'Guatemalan quetzal', 'Q')],
            country_code_iso3166_1_numeric='320',
            country_code_ioc='GUA',
            capitals=['Guatemala City'],
            region='Americas',
            subregion='Central America',
            top_level_domains=['.gt'],
            calling_codes=['+502'],
            bordering_countries_iso3166_1_alpha_3=['BLZ', 'SLV', 'HND', 'MEX'],
            area_in_square_kilometers=108889.0,
            latitude=15.5,
            longitude=-90.25,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Guatemalan',
            demonym_in_english_male='Guatemalan',
            alternative_spellings=['GT'],
        ))
        
        languages_for_GN: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_GN.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'Guinea',
            'Republic of Guinea',
            'GN',
            'GIN',
            flag_emoji='🇬🇳',
            languages=languages_for_GN,
            currencies=[Currency('GNF', 'Guinean franc', 'Fr')],
            country_code_iso3166_1_numeric='324',
            country_code_ioc='GUI',
            capitals=['Conakry'],
            region='Africa',
            subregion='Western Africa',
            top_level_domains=['.gn'],
            calling_codes=['+224'],
            bordering_countries_iso3166_1_alpha_3=['CIV', 'GNB', 'LBR', 'MLI', 'SEN', 'SLE'],
            area_in_square_kilometers=245857.0,
            latitude=11.0,
            longitude=-10.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Guinean',
            demonym_in_english_male='Guinean',
            alternative_spellings=['GN', 'Republic of Guinea', 'République de Guinée'],
        ))
        
        languages_for_GW: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("por"):
            languages_for_GW.append(language_utilities.get_language_from_code_iso639_3("por"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("pov"):
            languages_for_GW.append(language_utilities.get_language_from_code_iso639_3("pov"))
        result.append(Country(
            'Guinea-Bissau',
            'Republic of Guinea-Bissau',
            'GW',
            'GNB',
            flag_emoji='🇬🇼',
            languages=languages_for_GW,
            currencies=[Currency('XOF', 'West African CFA franc', 'Fr')],
            country_code_iso3166_1_numeric='624',
            country_code_ioc='GBS',
            capitals=['Bissau'],
            region='Africa',
            subregion='Western Africa',
            top_level_domains=['.gw'],
            calling_codes=['+245'],
            bordering_countries_iso3166_1_alpha_3=['GIN', 'SEN'],
            area_in_square_kilometers=36125.0,
            latitude=12.0,
            longitude=-15.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Guinea-Bissauan',
            demonym_in_english_male='Guinea-Bissauan',
            alternative_spellings=['GW', 'Republic of Guinea-Bissau', 'República da Guiné-Bissau'],
        ))
        
        languages_for_GY: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_GY.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Guyana',
            'Co-operative Republic of Guyana',
            'GY',
            'GUY',
            flag_emoji='🇬🇾',
            languages=languages_for_GY,
            currencies=[Currency('GYD', 'Guyanese dollar', '$')],
            country_code_iso3166_1_numeric='328',
            country_code_ioc='GUY',
            capitals=['Georgetown'],
            region='Americas',
            subregion='South America',
            top_level_domains=['.gy'],
            calling_codes=['+592'],
            bordering_countries_iso3166_1_alpha_3=['BRA', 'SUR', 'VEN'],
            area_in_square_kilometers=214969.0,
            latitude=5.0,
            longitude=-59.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Guyanese',
            demonym_in_english_male='Guyanese',
            alternative_spellings=['GY', 'Co-operative Republic of Guyana'],
        ))
        
        languages_for_HT: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_HT.append(language_utilities.get_language_from_code_iso639_3("fra"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("hat"):
            languages_for_HT.append(language_utilities.get_language_from_code_iso639_3("hat"))
        result.append(Country(
            'Haiti',
            'Republic of Haiti',
            'HT',
            'HTI',
            flag_emoji='🇭🇹',
            languages=languages_for_HT,
            currencies=[Currency('HTG', 'Haitian gourde', 'G')],
            country_code_iso3166_1_numeric='332',
            country_code_ioc='HAI',
            capitals=['Port-au-Prince'],
            region='Americas',
            subregion='Caribbean',
            top_level_domains=['.ht'],
            calling_codes=['+509'],
            bordering_countries_iso3166_1_alpha_3=['DOM'],
            area_in_square_kilometers=27750.0,
            latitude=19.0,
            longitude=-72.41666666,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Haitian',
            demonym_in_english_male='Haitian',
            alternative_spellings=['HT', 'Republic of Haiti', "République d'Haïti", 'Repiblik Ayiti'],
        ))
        
        languages_for_HN: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_HN.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Honduras',
            'Republic of Honduras',
            'HN',
            'HND',
            flag_emoji='🇭🇳',
            languages=languages_for_HN,
            currencies=[Currency('HNL', 'Honduran lempira', 'L')],
            country_code_iso3166_1_numeric='340',
            country_code_ioc='HON',
            capitals=['Tegucigalpa'],
            region='Americas',
            subregion='Central America',
            top_level_domains=['.hn'],
            calling_codes=['+504'],
            bordering_countries_iso3166_1_alpha_3=['GTM', 'SLV', 'NIC'],
            area_in_square_kilometers=112492.0,
            latitude=15.0,
            longitude=-86.5,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Honduran',
            demonym_in_english_male='Honduran',
            alternative_spellings=['HN', 'Republic of Honduras', 'República de Honduras'],
        ))
        
        languages_for_HU: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("hun"):
            languages_for_HU.append(language_utilities.get_language_from_code_iso639_3("hun"))
        result.append(Country(
            'Hungary',
            'Hungary',
            'HU',
            'HUN',
            flag_emoji='🇭🇺',
            languages=languages_for_HU,
            currencies=[Currency('HUF', 'Hungarian forint', 'Ft')],
            country_code_iso3166_1_numeric='348',
            country_code_ioc='HUN',
            capitals=['Budapest'],
            region='Europe',
            subregion='Central Europe',
            top_level_domains=['.hu'],
            calling_codes=['+36'],
            bordering_countries_iso3166_1_alpha_3=['AUT', 'HRV', 'ROU', 'SRB', 'SVK', 'SVN', 'UKR'],
            area_in_square_kilometers=93028.0,
            latitude=47.0,
            longitude=20.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Hungarian',
            demonym_in_english_male='Hungarian',
            alternative_spellings=['HU'],
        ))
        
        languages_for_IS: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("isl"):
            languages_for_IS.append(language_utilities.get_language_from_code_iso639_3("isl"))
        result.append(Country(
            'Iceland',
            'Iceland',
            'IS',
            'ISL',
            flag_emoji='🇮🇸',
            languages=languages_for_IS,
            currencies=[Currency('ISK', 'Icelandic króna', 'kr')],
            country_code_iso3166_1_numeric='352',
            country_code_ioc='ISL',
            capitals=['Reykjavik'],
            region='Europe',
            subregion='Northern Europe',
            top_level_domains=['.is'],
            calling_codes=['+354'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=103000.0,
            latitude=65.0,
            longitude=-18.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Icelander',
            demonym_in_english_male='Icelander',
            alternative_spellings=['IS', 'Island', 'Republic of Iceland', 'Lýðveldið Ísland'],
        ))
        
        languages_for_IN: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_IN.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("hin"):
            languages_for_IN.append(language_utilities.get_language_from_code_iso639_3("hin"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tam"):
            languages_for_IN.append(language_utilities.get_language_from_code_iso639_3("tam"))
        result.append(Country(
            'India',
            'Republic of India',
            'IN',
            'IND',
            flag_emoji='🇮🇳',
            languages=languages_for_IN,
            currencies=[Currency('INR', 'Indian rupee', '₹')],
            country_code_iso3166_1_numeric='356',
            country_code_ioc='IND',
            capitals=['New Delhi'],
            region='Asia',
            subregion='Southern Asia',
            top_level_domains=['.in'],
            calling_codes=['+91'],
            bordering_countries_iso3166_1_alpha_3=['BGD', 'BTN', 'MMR', 'CHN', 'NPL', 'PAK'],
            area_in_square_kilometers=3287590.0,
            latitude=20.0,
            longitude=77.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Indian',
            demonym_in_english_male='Indian',
            alternative_spellings=['IN', 'Bhārat', 'Republic of India', 'Bharat Ganrajya', 'இந்தியா'],
        ))
        
        languages_for_ID: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ind"):
            languages_for_ID.append(language_utilities.get_language_from_code_iso639_3("ind"))
        result.append(Country(
            'Indonesia',
            'Republic of Indonesia',
            'ID',
            'IDN',
            flag_emoji='🇮🇩',
            languages=languages_for_ID,
            currencies=[Currency('IDR', 'Indonesian rupiah', 'Rp')],
            country_code_iso3166_1_numeric='360',
            country_code_ioc='INA',
            capitals=['Jakarta'],
            region='Asia',
            subregion='South-Eastern Asia',
            top_level_domains=['.id'],
            calling_codes=['+62'],
            bordering_countries_iso3166_1_alpha_3=['TLS', 'MYS', 'PNG'],
            area_in_square_kilometers=1904569.0,
            latitude=-5.0,
            longitude=120.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Indonesian',
            demonym_in_english_male='Indonesian',
            alternative_spellings=['ID', 'Republic of Indonesia', 'Republik Indonesia'],
        ))
        
        languages_for_IR: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fas"):
            languages_for_IR.append(language_utilities.get_language_from_code_iso639_3("fas"))
        result.append(Country(
            'Iran',
            'Islamic Republic of Iran',
            'IR',
            'IRN',
            flag_emoji='🇮🇷',
            languages=languages_for_IR,
            currencies=[Currency('IRR', 'Iranian rial', '﷼')],
            country_code_iso3166_1_numeric='364',
            country_code_ioc='IRI',
            capitals=['Tehran'],
            region='Asia',
            subregion='Southern Asia',
            top_level_domains=['.ir', 'ایران.'],
            calling_codes=['+98'],
            bordering_countries_iso3166_1_alpha_3=['AFG', 'ARM', 'AZE', 'IRQ', 'PAK', 'TUR', 'TKM'],
            area_in_square_kilometers=1648195.0,
            latitude=32.0,
            longitude=53.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Iranian',
            demonym_in_english_male='Iranian',
            alternative_spellings=['IR', 'Islamic Republic of Iran', 'Iran, Islamic Republic of', 'Jomhuri-ye Eslāmi-ye Irān'],
        ))
        
        languages_for_IQ: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_IQ.append(language_utilities.get_language_from_code_iso639_3("ara"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("arc"):
            languages_for_IQ.append(language_utilities.get_language_from_code_iso639_3("arc"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ckb"):
            languages_for_IQ.append(language_utilities.get_language_from_code_iso639_3("ckb"))
        result.append(Country(
            'Iraq',
            'Republic of Iraq',
            'IQ',
            'IRQ',
            flag_emoji='🇮🇶',
            languages=languages_for_IQ,
            currencies=[Currency('IQD', 'Iraqi dinar', 'ع.د')],
            country_code_iso3166_1_numeric='368',
            country_code_ioc='IRQ',
            capitals=['Baghdad'],
            region='Asia',
            subregion='Western Asia',
            top_level_domains=['.iq'],
            calling_codes=['+964'],
            bordering_countries_iso3166_1_alpha_3=['IRN', 'JOR', 'KWT', 'SAU', 'SYR', 'TUR'],
            area_in_square_kilometers=438317.0,
            latitude=33.0,
            longitude=44.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Iraqi',
            demonym_in_english_male='Iraqi',
            alternative_spellings=['IQ', 'Republic of Iraq', 'Jumhūriyyat al-‘Irāq'],
        ))
        
        languages_for_IE: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_IE.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("gle"):
            languages_for_IE.append(language_utilities.get_language_from_code_iso639_3("gle"))
        result.append(Country(
            'Ireland',
            'Republic of Ireland',
            'IE',
            'IRL',
            flag_emoji='🇮🇪',
            languages=languages_for_IE,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='372',
            country_code_ioc='IRL',
            capitals=['Dublin'],
            region='Europe',
            subregion='Northern Europe',
            top_level_domains=['.ie'],
            calling_codes=['+353'],
            bordering_countries_iso3166_1_alpha_3=['GBR'],
            area_in_square_kilometers=70273.0,
            latitude=53.0,
            longitude=-8.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Irish',
            demonym_in_english_male='Irish',
            alternative_spellings=['IE', 'Éire', 'Republic of Ireland', 'Poblacht na hÉireann'],
        ))
        
        languages_for_IL: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_IL.append(language_utilities.get_language_from_code_iso639_3("ara"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("heb"):
            languages_for_IL.append(language_utilities.get_language_from_code_iso639_3("heb"))
        result.append(Country(
            'Israel',
            'State of Israel',
            'IL',
            'ISR',
            flag_emoji='🇮🇱',
            languages=languages_for_IL,
            currencies=[Currency('ILS', 'Israeli new shekel', '₪')],
            country_code_iso3166_1_numeric='376',
            country_code_ioc='ISR',
            capitals=['Jerusalem'],
            region='Asia',
            subregion='Western Asia',
            top_level_domains=['.il'],
            calling_codes=['+972'],
            bordering_countries_iso3166_1_alpha_3=['EGY', 'JOR', 'LBN', 'PSE', 'SYR'],
            area_in_square_kilometers=20770.0,
            latitude=31.47,
            longitude=35.13,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Israeli',
            demonym_in_english_male='Israeli',
            alternative_spellings=['IL', 'State of Israel', "Medīnat Yisrā'el"],
        ))
        
        languages_for_IT: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ita"):
            languages_for_IT.append(language_utilities.get_language_from_code_iso639_3("ita"))
        result.append(Country(
            'Italy',
            'Italian Republic',
            'IT',
            'ITA',
            flag_emoji='🇮🇹',
            languages=languages_for_IT,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='380',
            country_code_ioc='ITA',
            capitals=['Rome'],
            region='Europe',
            subregion='Southern Europe',
            top_level_domains=['.it'],
            calling_codes=['+39'],
            bordering_countries_iso3166_1_alpha_3=['AUT', 'FRA', 'SMR', 'SVN', 'CHE', 'VAT'],
            area_in_square_kilometers=301336.0,
            latitude=42.83333333,
            longitude=12.83333333,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Italian',
            demonym_in_english_male='Italian',
            alternative_spellings=['IT', 'Italian Republic', 'Repubblica italiana'],
        ))
        
        languages_for_CI: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_CI.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'Ivory Coast',
            "Republic of Côte d'Ivoire",
            'CI',
            'CIV',
            flag_emoji='🇨🇮',
            languages=languages_for_CI,
            currencies=[Currency('XOF', 'West African CFA franc', 'Fr')],
            country_code_iso3166_1_numeric='384',
            country_code_ioc='CIV',
            capitals=['Yamoussoukro'],
            region='Africa',
            subregion='Western Africa',
            top_level_domains=['.ci'],
            calling_codes=['+225'],
            bordering_countries_iso3166_1_alpha_3=['BFA', 'GHA', 'GIN', 'LBR', 'MLI'],
            area_in_square_kilometers=322463.0,
            latitude=8.0,
            longitude=-5.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Ivorian',
            demonym_in_english_male='Ivorian',
            alternative_spellings=['CI', "Côte d'Ivoire", "Cote d'Ivoire", 'Ivory Coast', "Republic of Côte d'Ivoire", "République de Côte d'Ivoire"],
        ))
        
        languages_for_JM: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_JM.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("jam"):
            languages_for_JM.append(language_utilities.get_language_from_code_iso639_3("jam"))
        result.append(Country(
            'Jamaica',
            'Jamaica',
            'JM',
            'JAM',
            flag_emoji='🇯🇲',
            languages=languages_for_JM,
            currencies=[Currency('JMD', 'Jamaican dollar', '$')],
            country_code_iso3166_1_numeric='388',
            country_code_ioc='JAM',
            capitals=['Kingston'],
            region='Americas',
            subregion='Caribbean',
            top_level_domains=['.jm'],
            calling_codes=['+1876'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=10991.0,
            latitude=18.25,
            longitude=-77.5,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Jamaican',
            demonym_in_english_male='Jamaican',
            alternative_spellings=['JM'],
        ))
        
        languages_for_JP: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("jpn"):
            languages_for_JP.append(language_utilities.get_language_from_code_iso639_3("jpn"))
        result.append(Country(
            'Japan',
            'Japan',
            'JP',
            'JPN',
            flag_emoji='🇯🇵',
            languages=languages_for_JP,
            currencies=[Currency('JPY', 'Japanese yen', '¥')],
            country_code_iso3166_1_numeric='392',
            country_code_ioc='JPN',
            capitals=['Tokyo'],
            region='Asia',
            subregion='Eastern Asia',
            top_level_domains=['.jp', '.みんな'],
            calling_codes=['+81'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=377930.0,
            latitude=36.0,
            longitude=138.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Japanese',
            demonym_in_english_male='Japanese',
            alternative_spellings=['JP', 'Nippon', 'Nihon'],
        ))
        
        languages_for_JO: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_JO.append(language_utilities.get_language_from_code_iso639_3("ara"))
        result.append(Country(
            'Jordan',
            'Hashemite Kingdom of Jordan',
            'JO',
            'JOR',
            flag_emoji='🇯🇴',
            languages=languages_for_JO,
            currencies=[Currency('JOD', 'Jordanian dinar', 'د.ا')],
            country_code_iso3166_1_numeric='400',
            country_code_ioc='JOR',
            capitals=['Amman'],
            region='Asia',
            subregion='Western Asia',
            top_level_domains=['.jo', 'الاردن.'],
            calling_codes=['+962'],
            bordering_countries_iso3166_1_alpha_3=['IRQ', 'ISR', 'PSE', 'SAU', 'SYR'],
            area_in_square_kilometers=89342.0,
            latitude=31.0,
            longitude=36.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Jordanian',
            demonym_in_english_male='Jordanian',
            alternative_spellings=['JO', 'Hashemite Kingdom of Jordan', 'al-Mamlakah al-Urdunīyah al-Hāshimīyah'],
        ))
        
        languages_for_KZ: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("kaz"):
            languages_for_KZ.append(language_utilities.get_language_from_code_iso639_3("kaz"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("rus"):
            languages_for_KZ.append(language_utilities.get_language_from_code_iso639_3("rus"))
        result.append(Country(
            'Kazakhstan',
            'Republic of Kazakhstan',
            'KZ',
            'KAZ',
            flag_emoji='🇰🇿',
            languages=languages_for_KZ,
            currencies=[Currency('KZT', 'Kazakhstani tenge', '₸')],
            country_code_iso3166_1_numeric='398',
            country_code_ioc='KAZ',
            capitals=['Astana'],
            region='Asia',
            subregion='Central Asia',
            top_level_domains=['.kz', '.қаз'],
            calling_codes=['+76', '+77'],
            bordering_countries_iso3166_1_alpha_3=['CHN', 'KGZ', 'RUS', 'TKM', 'UZB'],
            area_in_square_kilometers=2724900.0,
            latitude=48.0,
            longitude=68.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Kazakhstani',
            demonym_in_english_male='Kazakhstani',
            alternative_spellings=['KZ', 'Qazaqstan', 'Казахстан', 'Republic of Kazakhstan', 'Қазақстан Республикасы', 'Qazaqstan Respublïkası', 'Республика Казахстан', 'Respublika Kazakhstan'],
        ))
        
        languages_for_KE: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_KE.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("swa"):
            languages_for_KE.append(language_utilities.get_language_from_code_iso639_3("swa"))
        result.append(Country(
            'Kenya',
            'Republic of Kenya',
            'KE',
            'KEN',
            flag_emoji='🇰🇪',
            languages=languages_for_KE,
            currencies=[Currency('KES', 'Kenyan shilling', 'Sh')],
            country_code_iso3166_1_numeric='404',
            country_code_ioc='KEN',
            capitals=['Nairobi'],
            region='Africa',
            subregion='Eastern Africa',
            top_level_domains=['.ke'],
            calling_codes=['+254'],
            bordering_countries_iso3166_1_alpha_3=['ETH', 'SOM', 'SSD', 'TZA', 'UGA'],
            area_in_square_kilometers=580367.0,
            latitude=1.0,
            longitude=38.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Kenyan',
            demonym_in_english_male='Kenyan',
            alternative_spellings=['KE', 'Republic of Kenya', 'Jamhuri ya Kenya'],
        ))
        
        languages_for_KI: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_KI.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("gil"):
            languages_for_KI.append(language_utilities.get_language_from_code_iso639_3("gil"))
        result.append(Country(
            'Kiribati',
            'Independent and Sovereign Republic of Kiribati',
            'KI',
            'KIR',
            flag_emoji='🇰🇮',
            languages=languages_for_KI,
            currencies=[Currency('AUD', 'Australian dollar', '$'), Currency('KID', 'Kiribati dollar', '$')],
            country_code_iso3166_1_numeric='296',
            country_code_ioc='KIR',
            capitals=['South Tarawa'],
            region='Oceania',
            subregion='Micronesia',
            top_level_domains=['.ki'],
            calling_codes=['+686'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=811.0,
            latitude=1.41666666,
            longitude=173.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='I-Kiribati',
            demonym_in_english_male='I-Kiribati',
            alternative_spellings=['KI', 'Republic of Kiribati', 'Ribaberiki Kiribati'],
        ))
        
        languages_for_KW: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_KW.append(language_utilities.get_language_from_code_iso639_3("ara"))
        result.append(Country(
            'Kuwait',
            'State of Kuwait',
            'KW',
            'KWT',
            flag_emoji='🇰🇼',
            languages=languages_for_KW,
            currencies=[Currency('KWD', 'Kuwaiti dinar', 'د.ك')],
            country_code_iso3166_1_numeric='414',
            country_code_ioc='KUW',
            capitals=['Kuwait City'],
            region='Asia',
            subregion='Western Asia',
            top_level_domains=['.kw'],
            calling_codes=['+965'],
            bordering_countries_iso3166_1_alpha_3=['IRQ', 'SAU'],
            area_in_square_kilometers=17818.0,
            latitude=29.5,
            longitude=45.75,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Kuwaiti',
            demonym_in_english_male='Kuwaiti',
            alternative_spellings=['KW', 'State of Kuwait', 'Dawlat al-Kuwait'],
        ))
        
        languages_for_KG: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("kir"):
            languages_for_KG.append(language_utilities.get_language_from_code_iso639_3("kir"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("rus"):
            languages_for_KG.append(language_utilities.get_language_from_code_iso639_3("rus"))
        result.append(Country(
            'Kyrgyzstan',
            'Kyrgyz Republic',
            'KG',
            'KGZ',
            flag_emoji='🇰🇬',
            languages=languages_for_KG,
            currencies=[Currency('KGS', 'Kyrgyzstani som', 'с')],
            country_code_iso3166_1_numeric='417',
            country_code_ioc='KGZ',
            capitals=['Bishkek'],
            region='Asia',
            subregion='Central Asia',
            top_level_domains=['.kg'],
            calling_codes=['+996'],
            bordering_countries_iso3166_1_alpha_3=['CHN', 'KAZ', 'TJK', 'UZB'],
            area_in_square_kilometers=199951.0,
            latitude=41.0,
            longitude=75.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Kirghiz',
            demonym_in_english_male='Kirghiz',
            alternative_spellings=['KG', 'Киргизия', 'Kyrgyz Republic', 'Кыргыз Республикасы', 'Kyrgyz Respublikasy'],
        ))
        
        languages_for_LA: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("lao"):
            languages_for_LA.append(language_utilities.get_language_from_code_iso639_3("lao"))
        result.append(Country(
            'Laos',
            "Lao People's Democratic Republic",
            'LA',
            'LAO',
            flag_emoji='🇱🇦',
            languages=languages_for_LA,
            currencies=[Currency('LAK', 'Lao kip', '₭')],
            country_code_iso3166_1_numeric='418',
            country_code_ioc='LAO',
            capitals=['Vientiane'],
            region='Asia',
            subregion='South-Eastern Asia',
            top_level_domains=['.la'],
            calling_codes=['+856'],
            bordering_countries_iso3166_1_alpha_3=['MMR', 'KHM', 'CHN', 'THA', 'VNM'],
            area_in_square_kilometers=236800.0,
            latitude=18.0,
            longitude=105.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Laotian',
            demonym_in_english_male='Laotian',
            alternative_spellings=['LA', 'Lao', "Lao People's Democratic Republic", 'Sathalanalat Paxathipatai Paxaxon Lao'],
        ))
        
        languages_for_LV: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("lav"):
            languages_for_LV.append(language_utilities.get_language_from_code_iso639_3("lav"))
        result.append(Country(
            'Latvia',
            'Republic of Latvia',
            'LV',
            'LVA',
            flag_emoji='🇱🇻',
            languages=languages_for_LV,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='428',
            country_code_ioc='LAT',
            capitals=['Riga'],
            region='Europe',
            subregion='Northern Europe',
            top_level_domains=['.lv'],
            calling_codes=['+371'],
            bordering_countries_iso3166_1_alpha_3=['BLR', 'EST', 'LTU', 'RUS'],
            area_in_square_kilometers=64559.0,
            latitude=57.0,
            longitude=25.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Latvian',
            demonym_in_english_male='Latvian',
            alternative_spellings=['LV', 'Republic of Latvia', 'Latvijas Republika'],
        ))
        
        languages_for_LB: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_LB.append(language_utilities.get_language_from_code_iso639_3("ara"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_LB.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'Lebanon',
            'Lebanese Republic',
            'LB',
            'LBN',
            flag_emoji='🇱🇧',
            languages=languages_for_LB,
            currencies=[Currency('LBP', 'Lebanese pound', 'ل.ل')],
            country_code_iso3166_1_numeric='422',
            country_code_ioc='LBN',
            capitals=['Beirut'],
            region='Asia',
            subregion='Western Asia',
            top_level_domains=['.lb'],
            calling_codes=['+961'],
            bordering_countries_iso3166_1_alpha_3=['ISR', 'SYR'],
            area_in_square_kilometers=10452.0,
            latitude=33.83333333,
            longitude=35.83333333,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Lebanese',
            demonym_in_english_male='Lebanese',
            alternative_spellings=['LB', 'Lebanese Republic', 'Al-Jumhūrīyah Al-Libnānīyah'],
        ))
        
        languages_for_LS: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_LS.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("sot"):
            languages_for_LS.append(language_utilities.get_language_from_code_iso639_3("sot"))
        result.append(Country(
            'Lesotho',
            'Kingdom of Lesotho',
            'LS',
            'LSO',
            flag_emoji='🇱🇸',
            languages=languages_for_LS,
            currencies=[Currency('LSL', 'Lesotho loti', 'L'), Currency('ZAR', 'South African rand', 'R')],
            country_code_iso3166_1_numeric='426',
            country_code_ioc='LES',
            capitals=['Maseru'],
            region='Africa',
            subregion='Southern Africa',
            top_level_domains=['.ls'],
            calling_codes=['+266'],
            bordering_countries_iso3166_1_alpha_3=['ZAF'],
            area_in_square_kilometers=30355.0,
            latitude=-29.5,
            longitude=28.5,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Mosotho',
            demonym_in_english_male='Mosotho',
            alternative_spellings=['LS', 'Kingdom of Lesotho', 'Muso oa Lesotho'],
        ))
        
        languages_for_LR: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_LR.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Liberia',
            'Republic of Liberia',
            'LR',
            'LBR',
            flag_emoji='🇱🇷',
            languages=languages_for_LR,
            currencies=[Currency('LRD', 'Liberian dollar', '$')],
            country_code_iso3166_1_numeric='430',
            country_code_ioc='LBR',
            capitals=['Monrovia'],
            region='Africa',
            subregion='Western Africa',
            top_level_domains=['.lr'],
            calling_codes=['+231'],
            bordering_countries_iso3166_1_alpha_3=['GIN', 'CIV', 'SLE'],
            area_in_square_kilometers=111369.0,
            latitude=6.5,
            longitude=-9.5,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Liberian',
            demonym_in_english_male='Liberian',
            alternative_spellings=['LR', 'Republic of Liberia'],
        ))
        
        languages_for_LY: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_LY.append(language_utilities.get_language_from_code_iso639_3("ara"))
        result.append(Country(
            'Libya',
            'State of Libya',
            'LY',
            'LBY',
            flag_emoji='🇱🇾',
            languages=languages_for_LY,
            currencies=[Currency('LYD', 'Libyan dinar', 'ل.د')],
            country_code_iso3166_1_numeric='434',
            country_code_ioc='LBA',
            capitals=['Tripoli'],
            region='Africa',
            subregion='Northern Africa',
            top_level_domains=['.ly'],
            calling_codes=['+218'],
            bordering_countries_iso3166_1_alpha_3=['DZA', 'TCD', 'EGY', 'NER', 'SDN', 'TUN'],
            area_in_square_kilometers=1759540.0,
            latitude=25.0,
            longitude=17.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Libyan',
            demonym_in_english_male='Libyan',
            alternative_spellings=['LY', 'State of Libya', 'Dawlat Libya'],
        ))
        
        languages_for_LI: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("deu"):
            languages_for_LI.append(language_utilities.get_language_from_code_iso639_3("deu"))
        result.append(Country(
            'Liechtenstein',
            'Principality of Liechtenstein',
            'LI',
            'LIE',
            flag_emoji='🇱🇮',
            languages=languages_for_LI,
            currencies=[Currency('CHF', 'Swiss franc', 'Fr')],
            country_code_iso3166_1_numeric='438',
            country_code_ioc='LIE',
            capitals=['Vaduz'],
            region='Europe',
            subregion='Western Europe',
            top_level_domains=['.li'],
            calling_codes=['+423'],
            bordering_countries_iso3166_1_alpha_3=['AUT', 'CHE'],
            area_in_square_kilometers=160.0,
            latitude=47.26666666,
            longitude=9.53333333,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Liechtensteiner',
            demonym_in_english_male='Liechtensteiner',
            alternative_spellings=['LI', 'Principality of Liechtenstein', 'Fürstentum Liechtenstein'],
        ))
        
        languages_for_LT: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("lit"):
            languages_for_LT.append(language_utilities.get_language_from_code_iso639_3("lit"))
        result.append(Country(
            'Lithuania',
            'Republic of Lithuania',
            'LT',
            'LTU',
            flag_emoji='🇱🇹',
            languages=languages_for_LT,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='440',
            country_code_ioc='LTU',
            capitals=['Vilnius'],
            region='Europe',
            subregion='Northern Europe',
            top_level_domains=['.lt'],
            calling_codes=['+370'],
            bordering_countries_iso3166_1_alpha_3=['BLR', 'LVA', 'POL', 'RUS'],
            area_in_square_kilometers=65300.0,
            latitude=56.0,
            longitude=24.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Lithuanian',
            demonym_in_english_male='Lithuanian',
            alternative_spellings=['LT', 'Republic of Lithuania', 'Lietuvos Respublika'],
        ))
        
        languages_for_LU: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("deu"):
            languages_for_LU.append(language_utilities.get_language_from_code_iso639_3("deu"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_LU.append(language_utilities.get_language_from_code_iso639_3("fra"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ltz"):
            languages_for_LU.append(language_utilities.get_language_from_code_iso639_3("ltz"))
        result.append(Country(
            'Luxembourg',
            'Grand Duchy of Luxembourg',
            'LU',
            'LUX',
            flag_emoji='🇱🇺',
            languages=languages_for_LU,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='442',
            country_code_ioc='LUX',
            capitals=['Luxembourg'],
            region='Europe',
            subregion='Western Europe',
            top_level_domains=['.lu'],
            calling_codes=['+352'],
            bordering_countries_iso3166_1_alpha_3=['BEL', 'FRA', 'DEU'],
            area_in_square_kilometers=2586.0,
            latitude=49.75,
            longitude=6.16666666,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Luxembourger',
            demonym_in_english_male='Luxembourger',
            alternative_spellings=['LU', 'Grand Duchy of Luxembourg', 'Grand-Duché de Luxembourg', 'Großherzogtum Luxemburg', 'Groussherzogtum Lëtzebuerg'],
        ))
        
        languages_for_MG: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_MG.append(language_utilities.get_language_from_code_iso639_3("fra"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("mlg"):
            languages_for_MG.append(language_utilities.get_language_from_code_iso639_3("mlg"))
        result.append(Country(
            'Madagascar',
            'Republic of Madagascar',
            'MG',
            'MDG',
            flag_emoji='🇲🇬',
            languages=languages_for_MG,
            currencies=[Currency('MGA', 'Malagasy ariary', 'Ar')],
            country_code_iso3166_1_numeric='450',
            country_code_ioc='MAD',
            capitals=['Antananarivo'],
            region='Africa',
            subregion='Eastern Africa',
            top_level_domains=['.mg'],
            calling_codes=['+261'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=587041.0,
            latitude=-20.0,
            longitude=47.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Malagasy',
            demonym_in_english_male='Malagasy',
            alternative_spellings=['MG', 'Republic of Madagascar', "Repoblikan'i Madagasikara", 'République de Madagascar'],
        ))
        
        languages_for_MW: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_MW.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("nya"):
            languages_for_MW.append(language_utilities.get_language_from_code_iso639_3("nya"))
        result.append(Country(
            'Malawi',
            'Republic of Malawi',
            'MW',
            'MWI',
            flag_emoji='🇲🇼',
            languages=languages_for_MW,
            currencies=[Currency('MWK', 'Malawian kwacha', 'MK')],
            country_code_iso3166_1_numeric='454',
            country_code_ioc='MAW',
            capitals=['Lilongwe'],
            region='Africa',
            subregion='Eastern Africa',
            top_level_domains=['.mw'],
            calling_codes=['+265'],
            bordering_countries_iso3166_1_alpha_3=['MOZ', 'TZA', 'ZMB'],
            area_in_square_kilometers=118484.0,
            latitude=-13.5,
            longitude=34.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Malawian',
            demonym_in_english_male='Malawian',
            alternative_spellings=['MW', 'Republic of Malawi'],
        ))
        
        languages_for_MY: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_MY.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("msa"):
            languages_for_MY.append(language_utilities.get_language_from_code_iso639_3("msa"))
        result.append(Country(
            'Malaysia',
            'Malaysia',
            'MY',
            'MYS',
            flag_emoji='🇲🇾',
            languages=languages_for_MY,
            currencies=[Currency('MYR', 'Malaysian ringgit', 'RM')],
            country_code_iso3166_1_numeric='458',
            country_code_ioc='MAS',
            capitals=['Kuala Lumpur'],
            region='Asia',
            subregion='South-Eastern Asia',
            top_level_domains=['.my'],
            calling_codes=['+60'],
            bordering_countries_iso3166_1_alpha_3=['BRN', 'IDN', 'THA'],
            area_in_square_kilometers=330803.0,
            latitude=2.5,
            longitude=112.5,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Malaysian',
            demonym_in_english_male='Malaysian',
            alternative_spellings=['MY'],
        ))
        
        languages_for_MV: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("div"):
            languages_for_MV.append(language_utilities.get_language_from_code_iso639_3("div"))
        result.append(Country(
            'Maldives',
            'Republic of the Maldives',
            'MV',
            'MDV',
            flag_emoji='🇲🇻',
            languages=languages_for_MV,
            currencies=[Currency('MVR', 'Maldivian rufiyaa', '.ރ')],
            country_code_iso3166_1_numeric='462',
            country_code_ioc='MDV',
            capitals=['Malé'],
            region='Asia',
            subregion='Southern Asia',
            top_level_domains=['.mv'],
            calling_codes=['+960'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=300.0,
            latitude=3.25,
            longitude=73.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Maldivan',
            demonym_in_english_male='Maldivan',
            alternative_spellings=['MV', 'Maldive Islands', 'Republic of the Maldives', 'Dhivehi Raajjeyge Jumhooriyya'],
        ))
        
        languages_for_ML: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_ML.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'Mali',
            'Republic of Mali',
            'ML',
            'MLI',
            flag_emoji='🇲🇱',
            languages=languages_for_ML,
            currencies=[Currency('XOF', 'West African CFA franc', 'Fr')],
            country_code_iso3166_1_numeric='466',
            country_code_ioc='MLI',
            capitals=['Bamako'],
            region='Africa',
            subregion='Western Africa',
            top_level_domains=['.ml'],
            calling_codes=['+223'],
            bordering_countries_iso3166_1_alpha_3=['DZA', 'BFA', 'GIN', 'CIV', 'MRT', 'NER', 'SEN'],
            area_in_square_kilometers=1240192.0,
            latitude=17.0,
            longitude=-4.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Malian',
            demonym_in_english_male='Malian',
            alternative_spellings=['ML', 'Republic of Mali', 'République du Mali'],
        ))
        
        languages_for_MT: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_MT.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("mlt"):
            languages_for_MT.append(language_utilities.get_language_from_code_iso639_3("mlt"))
        result.append(Country(
            'Malta',
            'Republic of Malta',
            'MT',
            'MLT',
            flag_emoji='🇲🇹',
            languages=languages_for_MT,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='470',
            country_code_ioc='MLT',
            capitals=['Valletta'],
            region='Europe',
            subregion='Southern Europe',
            top_level_domains=['.mt'],
            calling_codes=['+356'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=316.0,
            latitude=35.83333333,
            longitude=14.58333333,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Maltese',
            demonym_in_english_male='Maltese',
            alternative_spellings=['MT', 'Republic of Malta', "Repubblika ta' Malta"],
        ))
        
        languages_for_MH: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_MH.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("mah"):
            languages_for_MH.append(language_utilities.get_language_from_code_iso639_3("mah"))
        result.append(Country(
            'Marshall Islands',
            'Republic of the Marshall Islands',
            'MH',
            'MHL',
            flag_emoji='🇲🇭',
            languages=languages_for_MH,
            currencies=[Currency('USD', 'United States dollar', '$')],
            country_code_iso3166_1_numeric='584',
            country_code_ioc='MHL',
            capitals=['Majuro'],
            region='Oceania',
            subregion='Micronesia',
            top_level_domains=['.mh'],
            calling_codes=['+692'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=181.0,
            latitude=9.0,
            longitude=168.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Marshallese',
            demonym_in_english_male='Marshallese',
            alternative_spellings=['MH', 'Republic of the Marshall Islands', 'Aolepān Aorōkin M̧ajeļ'],
        ))
        
        languages_for_MR: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_MR.append(language_utilities.get_language_from_code_iso639_3("ara"))
        result.append(Country(
            'Mauritania',
            'Islamic Republic of Mauritania',
            'MR',
            'MRT',
            flag_emoji='🇲🇷',
            languages=languages_for_MR,
            currencies=[Currency('MRU', 'Mauritanian ouguiya', 'UM')],
            country_code_iso3166_1_numeric='478',
            country_code_ioc='MTN',
            capitals=['Nouakchott'],
            region='Africa',
            subregion='Western Africa',
            top_level_domains=['.mr'],
            calling_codes=['+222'],
            bordering_countries_iso3166_1_alpha_3=['DZA', 'MLI', 'SEN', 'ESH'],
            area_in_square_kilometers=1030700.0,
            latitude=20.0,
            longitude=-12.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Mauritanian',
            demonym_in_english_male='Mauritanian',
            alternative_spellings=['MR', 'Islamic Republic of Mauritania', 'al-Jumhūriyyah al-ʾIslāmiyyah al-Mūrītāniyyah'],
        ))
        
        languages_for_MU: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_MU.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_MU.append(language_utilities.get_language_from_code_iso639_3("fra"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("mfe"):
            languages_for_MU.append(language_utilities.get_language_from_code_iso639_3("mfe"))
        result.append(Country(
            'Mauritius',
            'Republic of Mauritius',
            'MU',
            'MUS',
            flag_emoji='🇲🇺',
            languages=languages_for_MU,
            currencies=[Currency('MUR', 'Mauritian rupee', '₨')],
            country_code_iso3166_1_numeric='480',
            country_code_ioc='MRI',
            capitals=['Port Louis'],
            region='Africa',
            subregion='Eastern Africa',
            top_level_domains=['.mu'],
            calling_codes=['+230'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=2040.0,
            latitude=-20.28333333,
            longitude=57.55,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Mauritian',
            demonym_in_english_male='Mauritian',
            alternative_spellings=['MU', 'Republic of Mauritius', 'République de Maurice'],
        ))
        
        languages_for_MX: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_MX.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Mexico',
            'United Mexican States',
            'MX',
            'MEX',
            flag_emoji='🇲🇽',
            languages=languages_for_MX,
            currencies=[Currency('MXN', 'Mexican peso', '$')],
            country_code_iso3166_1_numeric='484',
            country_code_ioc='MEX',
            capitals=['Mexico City'],
            region='Americas',
            subregion='North America',
            top_level_domains=['.mx'],
            calling_codes=['+52'],
            bordering_countries_iso3166_1_alpha_3=['BLZ', 'GTM', 'USA'],
            area_in_square_kilometers=1964375.0,
            latitude=23.0,
            longitude=-102.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Mexican',
            demonym_in_english_male='Mexican',
            alternative_spellings=['MX', 'Mexicanos', 'United Mexican States', 'Estados Unidos Mexicanos'],
        ))
        
        languages_for_FM: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_FM.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Micronesia',
            'Federated States of Micronesia',
            'FM',
            'FSM',
            flag_emoji='🇫🇲',
            languages=languages_for_FM,
            currencies=[],
            country_code_iso3166_1_numeric='583',
            country_code_ioc='FSM',
            capitals=['Palikir'],
            region='Oceania',
            subregion='Micronesia',
            top_level_domains=['.fm'],
            calling_codes=['+691'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=702.0,
            latitude=6.91666666,
            longitude=158.25,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Micronesian',
            demonym_in_english_male='Micronesian',
            alternative_spellings=['FM', 'Federated States of Micronesia', 'Micronesia, Federated States of'],
        ))
        
        languages_for_MD: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ron"):
            languages_for_MD.append(language_utilities.get_language_from_code_iso639_3("ron"))
        result.append(Country(
            'Moldova',
            'Republic of Moldova',
            'MD',
            'MDA',
            flag_emoji='🇲🇩',
            languages=languages_for_MD,
            currencies=[Currency('MDL', 'Moldovan leu', 'L')],
            country_code_iso3166_1_numeric='498',
            country_code_ioc='MDA',
            capitals=['Chișinău'],
            region='Europe',
            subregion='Eastern Europe',
            top_level_domains=['.md'],
            calling_codes=['+373'],
            bordering_countries_iso3166_1_alpha_3=['ROU', 'UKR'],
            area_in_square_kilometers=33846.0,
            latitude=47.0,
            longitude=29.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Moldovan',
            demonym_in_english_male='Moldovan',
            alternative_spellings=['MD', 'Moldova, Republic of', 'Republic of Moldova', 'Republica Moldova'],
        ))
        
        languages_for_MC: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_MC.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'Monaco',
            'Principality of Monaco',
            'MC',
            'MCO',
            flag_emoji='🇲🇨',
            languages=languages_for_MC,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='492',
            country_code_ioc='MON',
            capitals=['Monaco'],
            region='Europe',
            subregion='Western Europe',
            top_level_domains=['.mc'],
            calling_codes=['+377'],
            bordering_countries_iso3166_1_alpha_3=['FRA'],
            area_in_square_kilometers=2.02,
            latitude=43.73333333,
            longitude=7.4,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Monegasque',
            demonym_in_english_male='Monegasque',
            alternative_spellings=['MC', 'Principality of Monaco', 'Principauté de Monaco'],
        ))
        
        languages_for_MN: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("mon"):
            languages_for_MN.append(language_utilities.get_language_from_code_iso639_3("mon"))
        result.append(Country(
            'Mongolia',
            'Mongolia',
            'MN',
            'MNG',
            flag_emoji='🇲🇳',
            languages=languages_for_MN,
            currencies=[Currency('MNT', 'Mongolian tögrög', '₮')],
            country_code_iso3166_1_numeric='496',
            country_code_ioc='MGL',
            capitals=['Ulan Bator'],
            region='Asia',
            subregion='Eastern Asia',
            top_level_domains=['.mn'],
            calling_codes=['+976'],
            bordering_countries_iso3166_1_alpha_3=['CHN', 'RUS'],
            area_in_square_kilometers=1564110.0,
            latitude=46.0,
            longitude=105.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Mongolian',
            demonym_in_english_male='Mongolian',
            alternative_spellings=['MN'],
        ))
        
        languages_for_ME: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("cnr"):
            languages_for_ME.append(language_utilities.get_language_from_code_iso639_3("cnr"))
        result.append(Country(
            'Montenegro',
            'Montenegro',
            'ME',
            'MNE',
            flag_emoji='🇲🇪',
            languages=languages_for_ME,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='499',
            country_code_ioc='MNE',
            capitals=['Podgorica'],
            region='Europe',
            subregion='Southeast Europe',
            top_level_domains=['.me'],
            calling_codes=['+382'],
            bordering_countries_iso3166_1_alpha_3=['ALB', 'BIH', 'HRV', 'UNK', 'SRB'],
            area_in_square_kilometers=13812.0,
            latitude=42.5,
            longitude=19.3,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Montenegrin',
            demonym_in_english_male='Montenegrin',
            alternative_spellings=['ME', 'Crna Gora'],
        ))
        
        languages_for_MA: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_MA.append(language_utilities.get_language_from_code_iso639_3("ara"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ber"):
            languages_for_MA.append(language_utilities.get_language_from_code_iso639_3("ber"))
        result.append(Country(
            'Morocco',
            'Kingdom of Morocco',
            'MA',
            'MAR',
            flag_emoji='🇲🇦',
            languages=languages_for_MA,
            currencies=[Currency('MAD', 'Moroccan dirham', 'د.م.')],
            country_code_iso3166_1_numeric='504',
            country_code_ioc='MAR',
            capitals=['Rabat'],
            region='Africa',
            subregion='Northern Africa',
            top_level_domains=['.ma', 'المغرب.'],
            calling_codes=['+212'],
            bordering_countries_iso3166_1_alpha_3=['DZA', 'ESH', 'ESP'],
            area_in_square_kilometers=446550.0,
            latitude=32.0,
            longitude=-5.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Moroccan',
            demonym_in_english_male='Moroccan',
            alternative_spellings=['MA', 'Kingdom of Morocco', 'Al-Mamlakah al-Maġribiyah'],
        ))
        
        languages_for_MZ: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("por"):
            languages_for_MZ.append(language_utilities.get_language_from_code_iso639_3("por"))
        result.append(Country(
            'Mozambique',
            'Republic of Mozambique',
            'MZ',
            'MOZ',
            flag_emoji='🇲🇿',
            languages=languages_for_MZ,
            currencies=[Currency('MZN', 'Mozambican metical', 'MT')],
            country_code_iso3166_1_numeric='508',
            country_code_ioc='MOZ',
            capitals=['Maputo'],
            region='Africa',
            subregion='Eastern Africa',
            top_level_domains=['.mz'],
            calling_codes=['+258'],
            bordering_countries_iso3166_1_alpha_3=['MWI', 'ZAF', 'SWZ', 'TZA', 'ZMB', 'ZWE'],
            area_in_square_kilometers=801590.0,
            latitude=-18.25,
            longitude=35.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Mozambican',
            demonym_in_english_male='Mozambican',
            alternative_spellings=['MZ', 'Republic of Mozambique', 'República de Moçambique'],
        ))
        
        languages_for_MM: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("mya"):
            languages_for_MM.append(language_utilities.get_language_from_code_iso639_3("mya"))
        result.append(Country(
            'Myanmar',
            'Republic of the Union of Myanmar',
            'MM',
            'MMR',
            flag_emoji='🇲🇲',
            languages=languages_for_MM,
            currencies=[Currency('MMK', 'Burmese kyat', 'Ks')],
            country_code_iso3166_1_numeric='104',
            country_code_ioc='MYA',
            capitals=['Naypyidaw'],
            region='Asia',
            subregion='South-Eastern Asia',
            top_level_domains=['.mm'],
            calling_codes=['+95'],
            bordering_countries_iso3166_1_alpha_3=['BGD', 'CHN', 'IND', 'LAO', 'THA'],
            area_in_square_kilometers=676578.0,
            latitude=22.0,
            longitude=98.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Burmese',
            demonym_in_english_male='Burmese',
            alternative_spellings=['MM', 'Burma', 'Republic of the Union of Myanmar', 'Pyidaunzu Thanmăda Myăma Nainngandaw'],
        ))
        
        languages_for_NA: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("afr"):
            languages_for_NA.append(language_utilities.get_language_from_code_iso639_3("afr"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("deu"):
            languages_for_NA.append(language_utilities.get_language_from_code_iso639_3("deu"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_NA.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("her"):
            languages_for_NA.append(language_utilities.get_language_from_code_iso639_3("her"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("hgm"):
            languages_for_NA.append(language_utilities.get_language_from_code_iso639_3("hgm"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("kwn"):
            languages_for_NA.append(language_utilities.get_language_from_code_iso639_3("kwn"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("loz"):
            languages_for_NA.append(language_utilities.get_language_from_code_iso639_3("loz"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ndo"):
            languages_for_NA.append(language_utilities.get_language_from_code_iso639_3("ndo"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tsn"):
            languages_for_NA.append(language_utilities.get_language_from_code_iso639_3("tsn"))
        result.append(Country(
            'Namibia',
            'Republic of Namibia',
            'NA',
            'NAM',
            flag_emoji='🇳🇦',
            languages=languages_for_NA,
            currencies=[Currency('NAD', 'Namibian dollar', '$'), Currency('ZAR', 'South African rand', 'R')],
            country_code_iso3166_1_numeric='516',
            country_code_ioc='NAM',
            capitals=['Windhoek'],
            region='Africa',
            subregion='Southern Africa',
            top_level_domains=['.na'],
            calling_codes=['+264'],
            bordering_countries_iso3166_1_alpha_3=['AGO', 'BWA', 'ZAF', 'ZMB'],
            area_in_square_kilometers=825615.0,
            latitude=-22.0,
            longitude=17.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Namibian',
            demonym_in_english_male='Namibian',
            alternative_spellings=['NA', 'Namibië', 'Republic of Namibia'],
        ))
        
        languages_for_NR: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_NR.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("nau"):
            languages_for_NR.append(language_utilities.get_language_from_code_iso639_3("nau"))
        result.append(Country(
            'Nauru',
            'Republic of Nauru',
            'NR',
            'NRU',
            flag_emoji='🇳🇷',
            languages=languages_for_NR,
            currencies=[Currency('AUD', 'Australian dollar', '$')],
            country_code_iso3166_1_numeric='520',
            country_code_ioc='NRU',
            capitals=['Yaren'],
            region='Oceania',
            subregion='Micronesia',
            top_level_domains=['.nr'],
            calling_codes=['+674'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=21.0,
            latitude=-0.53333333,
            longitude=166.91666666,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Nauruan',
            demonym_in_english_male='Nauruan',
            alternative_spellings=['NR', 'Naoero', 'Pleasant Island', 'Republic of Nauru', 'Ripublik Naoero'],
        ))
        
        languages_for_NP: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("nep"):
            languages_for_NP.append(language_utilities.get_language_from_code_iso639_3("nep"))
        result.append(Country(
            'Nepal',
            'Federal Democratic Republic of Nepal',
            'NP',
            'NPL',
            flag_emoji='🇳🇵',
            languages=languages_for_NP,
            currencies=[Currency('NPR', 'Nepalese rupee', '₨')],
            country_code_iso3166_1_numeric='524',
            country_code_ioc='NEP',
            capitals=['Kathmandu'],
            region='Asia',
            subregion='Southern Asia',
            top_level_domains=['.np'],
            calling_codes=['+977'],
            bordering_countries_iso3166_1_alpha_3=['CHN', 'IND'],
            area_in_square_kilometers=147181.0,
            latitude=28.0,
            longitude=84.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Nepalese',
            demonym_in_english_male='Nepalese',
            alternative_spellings=['NP', 'Federal Democratic Republic of Nepal', 'Loktāntrik Ganatantra Nepāl'],
        ))
        
        languages_for_NL: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("nld"):
            languages_for_NL.append(language_utilities.get_language_from_code_iso639_3("nld"))
        result.append(Country(
            'Netherlands',
            'Kingdom of the Netherlands',
            'NL',
            'NLD',
            flag_emoji='🇳🇱',
            languages=languages_for_NL,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='528',
            country_code_ioc='NED',
            capitals=['Amsterdam'],
            region='Europe',
            subregion='Western Europe',
            top_level_domains=['.nl'],
            calling_codes=['+31'],
            bordering_countries_iso3166_1_alpha_3=['BEL', 'DEU'],
            area_in_square_kilometers=41850.0,
            latitude=52.5,
            longitude=5.75,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Dutch',
            demonym_in_english_male='Dutch',
            alternative_spellings=['NL', 'Holland', 'Nederland', 'The Netherlands'],
        ))
        
        languages_for_NZ: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_NZ.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("mri"):
            languages_for_NZ.append(language_utilities.get_language_from_code_iso639_3("mri"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("nzs"):
            languages_for_NZ.append(language_utilities.get_language_from_code_iso639_3("nzs"))
        result.append(Country(
            'New Zealand',
            'New Zealand',
            'NZ',
            'NZL',
            flag_emoji='🇳🇿',
            languages=languages_for_NZ,
            currencies=[Currency('NZD', 'New Zealand dollar', '$')],
            country_code_iso3166_1_numeric='554',
            country_code_ioc='NZL',
            capitals=['Wellington'],
            region='Oceania',
            subregion='Australia and New Zealand',
            top_level_domains=['.nz'],
            calling_codes=['+64'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=270467.0,
            latitude=-41.0,
            longitude=174.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='New Zealander',
            demonym_in_english_male='New Zealander',
            alternative_spellings=['NZ', 'Aotearoa'],
        ))
        
        languages_for_NI: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_NI.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Nicaragua',
            'Republic of Nicaragua',
            'NI',
            'NIC',
            flag_emoji='🇳🇮',
            languages=languages_for_NI,
            currencies=[Currency('NIO', 'Nicaraguan córdoba', 'C$')],
            country_code_iso3166_1_numeric='558',
            country_code_ioc='NCA',
            capitals=['Managua'],
            region='Americas',
            subregion='Central America',
            top_level_domains=['.ni'],
            calling_codes=['+505'],
            bordering_countries_iso3166_1_alpha_3=['CRI', 'HND'],
            area_in_square_kilometers=130373.0,
            latitude=13.0,
            longitude=-85.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Nicaraguan',
            demonym_in_english_male='Nicaraguan',
            alternative_spellings=['NI', 'Republic of Nicaragua', 'República de Nicaragua'],
        ))
        
        languages_for_NE: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_NE.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'Niger',
            'Republic of Niger',
            'NE',
            'NER',
            flag_emoji='🇳🇪',
            languages=languages_for_NE,
            currencies=[Currency('XOF', 'West African CFA franc', 'Fr')],
            country_code_iso3166_1_numeric='562',
            country_code_ioc='NIG',
            capitals=['Niamey'],
            region='Africa',
            subregion='Western Africa',
            top_level_domains=['.ne'],
            calling_codes=['+227'],
            bordering_countries_iso3166_1_alpha_3=['DZA', 'BEN', 'BFA', 'TCD', 'LBY', 'MLI', 'NGA'],
            area_in_square_kilometers=1267000.0,
            latitude=16.0,
            longitude=8.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Nigerien',
            demonym_in_english_male='Nigerien',
            alternative_spellings=['NE', 'Nijar'],
        ))
        
        languages_for_NG: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_NG.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Nigeria',
            'Federal Republic of Nigeria',
            'NG',
            'NGA',
            flag_emoji='🇳🇬',
            languages=languages_for_NG,
            currencies=[Currency('NGN', 'Nigerian naira', '₦')],
            country_code_iso3166_1_numeric='566',
            country_code_ioc='NGR',
            capitals=['Abuja'],
            region='Africa',
            subregion='Western Africa',
            top_level_domains=['.ng'],
            calling_codes=['+234'],
            bordering_countries_iso3166_1_alpha_3=['BEN', 'CMR', 'TCD', 'NER'],
            area_in_square_kilometers=923768.0,
            latitude=10.0,
            longitude=8.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Nigerian',
            demonym_in_english_male='Nigerian',
            alternative_spellings=['NG', 'Nijeriya', 'Naíjíríà', 'Federal Republic of Nigeria'],
        ))
        
        languages_for_KP: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("kor"):
            languages_for_KP.append(language_utilities.get_language_from_code_iso639_3("kor"))
        result.append(Country(
            'North Korea',
            "Democratic People's Republic of Korea",
            'KP',
            'PRK',
            flag_emoji='🇰🇵',
            languages=languages_for_KP,
            currencies=[Currency('KPW', 'North Korean won', '₩')],
            country_code_iso3166_1_numeric='408',
            country_code_ioc='PRK',
            capitals=['Pyongyang'],
            region='Asia',
            subregion='Eastern Asia',
            top_level_domains=['.kp'],
            calling_codes=['+850'],
            bordering_countries_iso3166_1_alpha_3=['CHN', 'KOR', 'RUS'],
            area_in_square_kilometers=120538.0,
            latitude=40.0,
            longitude=127.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='North Korean',
            demonym_in_english_male='North Korean',
            alternative_spellings=['KP', "Democratic People's Republic of Korea", 'DPRK', '조선민주주의인민공화국', 'Chosŏn Minjujuŭi Inmin Konghwaguk', "Korea, Democratic People's Republic of", '북한', '북조선'],
        ))
        
        languages_for_MK: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("mkd"):
            languages_for_MK.append(language_utilities.get_language_from_code_iso639_3("mkd"))
        result.append(Country(
            'North Macedonia',
            'Republic of North Macedonia',
            'MK',
            'MKD',
            flag_emoji='🇲🇰',
            languages=languages_for_MK,
            currencies=[Currency('MKD', 'denar', 'den')],
            country_code_iso3166_1_numeric='807',
            country_code_ioc='MKD',
            capitals=['Skopje'],
            region='Europe',
            subregion='Southeast Europe',
            top_level_domains=['.mk'],
            calling_codes=['+389'],
            bordering_countries_iso3166_1_alpha_3=['ALB', 'BGR', 'GRC', 'UNK', 'SRB'],
            area_in_square_kilometers=25713.0,
            latitude=41.83333333,
            longitude=22.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Macedonian',
            demonym_in_english_male='Macedonian',
            alternative_spellings=['MK', 'The former Yugoslav Republic of Macedonia', 'Republic of North Macedonia', 'Macedonia, The Former Yugoslav Republic of', 'Република Северна Македонија', 'Macedonia'],
        ))
        
        languages_for_NO: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("nno"):
            languages_for_NO.append(language_utilities.get_language_from_code_iso639_3("nno"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("nob"):
            languages_for_NO.append(language_utilities.get_language_from_code_iso639_3("nob"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("smi"):
            languages_for_NO.append(language_utilities.get_language_from_code_iso639_3("smi"))
        result.append(Country(
            'Norway',
            'Kingdom of Norway',
            'NO',
            'NOR',
            flag_emoji='🇳🇴',
            languages=languages_for_NO,
            currencies=[Currency('NOK', 'Norwegian krone', 'kr')],
            country_code_iso3166_1_numeric='578',
            country_code_ioc='NOR',
            capitals=['Oslo'],
            region='Europe',
            subregion='Northern Europe',
            top_level_domains=['.no'],
            calling_codes=['+47'],
            bordering_countries_iso3166_1_alpha_3=['FIN', 'SWE', 'RUS'],
            area_in_square_kilometers=323802.0,
            latitude=62.0,
            longitude=10.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Norwegian',
            demonym_in_english_male='Norwegian',
            alternative_spellings=['NO', 'Norge', 'Noreg', 'Kingdom of Norway', 'Kongeriket Norge', 'Kongeriket Noreg'],
        ))
        
        languages_for_OM: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_OM.append(language_utilities.get_language_from_code_iso639_3("ara"))
        result.append(Country(
            'Oman',
            'Sultanate of Oman',
            'OM',
            'OMN',
            flag_emoji='🇴🇲',
            languages=languages_for_OM,
            currencies=[Currency('OMR', 'Omani rial', 'ر.ع.')],
            country_code_iso3166_1_numeric='512',
            country_code_ioc='OMA',
            capitals=['Muscat'],
            region='Asia',
            subregion='Western Asia',
            top_level_domains=['.om'],
            calling_codes=['+968'],
            bordering_countries_iso3166_1_alpha_3=['SAU', 'ARE', 'YEM'],
            area_in_square_kilometers=309500.0,
            latitude=21.0,
            longitude=57.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Omani',
            demonym_in_english_male='Omani',
            alternative_spellings=['OM', 'Sultanate of Oman', 'Salṭanat ʻUmān'],
        ))
        
        languages_for_PK: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_PK.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("urd"):
            languages_for_PK.append(language_utilities.get_language_from_code_iso639_3("urd"))
        result.append(Country(
            'Pakistan',
            'Islamic Republic of Pakistan',
            'PK',
            'PAK',
            flag_emoji='🇵🇰',
            languages=languages_for_PK,
            currencies=[Currency('PKR', 'Pakistani rupee', '₨')],
            country_code_iso3166_1_numeric='586',
            country_code_ioc='PAK',
            capitals=['Islamabad'],
            region='Asia',
            subregion='Southern Asia',
            top_level_domains=['.pk'],
            calling_codes=['+92'],
            bordering_countries_iso3166_1_alpha_3=['AFG', 'CHN', 'IND', 'IRN'],
            area_in_square_kilometers=881912.0,
            latitude=30.0,
            longitude=70.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Pakistani',
            demonym_in_english_male='Pakistani',
            alternative_spellings=['PK', 'Pākistān', 'Islamic Republic of Pakistan', "Islāmī Jumhūriya'eh Pākistān"],
        ))
        
        languages_for_PW: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_PW.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("pau"):
            languages_for_PW.append(language_utilities.get_language_from_code_iso639_3("pau"))
        result.append(Country(
            'Palau',
            'Republic of Palau',
            'PW',
            'PLW',
            flag_emoji='🇵🇼',
            languages=languages_for_PW,
            currencies=[Currency('USD', 'United States dollar', '$')],
            country_code_iso3166_1_numeric='585',
            country_code_ioc='PLW',
            capitals=['Ngerulmud'],
            region='Oceania',
            subregion='Micronesia',
            top_level_domains=['.pw'],
            calling_codes=['+680'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=459.0,
            latitude=7.5,
            longitude=134.5,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Palauan',
            demonym_in_english_male='Palauan',
            alternative_spellings=['PW', 'Republic of Palau', 'Beluu er a Belau'],
        ))
        
        languages_for_PA: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_PA.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Panama',
            'Republic of Panama',
            'PA',
            'PAN',
            flag_emoji='🇵🇦',
            languages=languages_for_PA,
            currencies=[Currency('PAB', 'Panamanian balboa', 'B/.'), Currency('USD', 'United States dollar', '$')],
            country_code_iso3166_1_numeric='591',
            country_code_ioc='PAN',
            capitals=['Panama City'],
            region='Americas',
            subregion='Central America',
            top_level_domains=['.pa'],
            calling_codes=['+507'],
            bordering_countries_iso3166_1_alpha_3=['COL', 'CRI'],
            area_in_square_kilometers=75417.0,
            latitude=9.0,
            longitude=-80.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Panamanian',
            demonym_in_english_male='Panamanian',
            alternative_spellings=['PA', 'Republic of Panama', 'República de Panamá'],
        ))
        
        languages_for_PG: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_PG.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("hmo"):
            languages_for_PG.append(language_utilities.get_language_from_code_iso639_3("hmo"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tpi"):
            languages_for_PG.append(language_utilities.get_language_from_code_iso639_3("tpi"))
        result.append(Country(
            'Papua New Guinea',
            'Independent State of Papua New Guinea',
            'PG',
            'PNG',
            flag_emoji='🇵🇬',
            languages=languages_for_PG,
            currencies=[Currency('PGK', 'Papua New Guinean kina', 'K')],
            country_code_iso3166_1_numeric='598',
            country_code_ioc='PNG',
            capitals=['Port Moresby'],
            region='Oceania',
            subregion='Melanesia',
            top_level_domains=['.pg'],
            calling_codes=['+675'],
            bordering_countries_iso3166_1_alpha_3=['IDN'],
            area_in_square_kilometers=462840.0,
            latitude=-6.0,
            longitude=147.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Papua New Guinean',
            demonym_in_english_male='Papua New Guinean',
            alternative_spellings=['PG', 'Independent State of Papua New Guinea', 'Independen Stet bilong Papua Niugini'],
        ))
        
        languages_for_PY: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("grn"):
            languages_for_PY.append(language_utilities.get_language_from_code_iso639_3("grn"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_PY.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Paraguay',
            'Republic of Paraguay',
            'PY',
            'PRY',
            flag_emoji='🇵🇾',
            languages=languages_for_PY,
            currencies=[Currency('PYG', 'Paraguayan guaraní', '₲')],
            country_code_iso3166_1_numeric='600',
            country_code_ioc='PAR',
            capitals=['Asunción'],
            region='Americas',
            subregion='South America',
            top_level_domains=['.py'],
            calling_codes=['+595'],
            bordering_countries_iso3166_1_alpha_3=['ARG', 'BOL', 'BRA'],
            area_in_square_kilometers=406752.0,
            latitude=-23.0,
            longitude=-58.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Paraguayan',
            demonym_in_english_male='Paraguayan',
            alternative_spellings=['PY', 'Republic of Paraguay', 'República del Paraguay', 'Tetã Paraguái'],
        ))
        
        languages_for_PE: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("aym"):
            languages_for_PE.append(language_utilities.get_language_from_code_iso639_3("aym"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("que"):
            languages_for_PE.append(language_utilities.get_language_from_code_iso639_3("que"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_PE.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Peru',
            'Republic of Peru',
            'PE',
            'PER',
            flag_emoji='🇵🇪',
            languages=languages_for_PE,
            currencies=[Currency('PEN', 'Peruvian sol', 'S/.')],
            country_code_iso3166_1_numeric='604',
            country_code_ioc='PER',
            capitals=['Lima'],
            region='Americas',
            subregion='South America',
            top_level_domains=['.pe'],
            calling_codes=['+51'],
            bordering_countries_iso3166_1_alpha_3=['BOL', 'BRA', 'CHL', 'COL', 'ECU'],
            area_in_square_kilometers=1285216.0,
            latitude=-10.0,
            longitude=-76.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Peruvian',
            demonym_in_english_male='Peruvian',
            alternative_spellings=['PE', 'Republic of Peru', 'República del Perú'],
        ))
        
        languages_for_PH: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_PH.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fil"):
            languages_for_PH.append(language_utilities.get_language_from_code_iso639_3("fil"))
        result.append(Country(
            'Philippines',
            'Republic of the Philippines',
            'PH',
            'PHL',
            flag_emoji='🇵🇭',
            languages=languages_for_PH,
            currencies=[Currency('PHP', 'Philippine peso', '₱')],
            country_code_iso3166_1_numeric='608',
            country_code_ioc='PHI',
            capitals=['Manila'],
            region='Asia',
            subregion='South-Eastern Asia',
            top_level_domains=['.ph'],
            calling_codes=['+63'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=342353.0,
            latitude=13.0,
            longitude=122.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Filipino',
            demonym_in_english_male='Filipino',
            alternative_spellings=['PH', 'Republic of the Philippines', 'Repúblika ng Pilipinas'],
        ))
        
        languages_for_PL: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("pol"):
            languages_for_PL.append(language_utilities.get_language_from_code_iso639_3("pol"))
        result.append(Country(
            'Poland',
            'Republic of Poland',
            'PL',
            'POL',
            flag_emoji='🇵🇱',
            languages=languages_for_PL,
            currencies=[Currency('PLN', 'Polish złoty', 'zł')],
            country_code_iso3166_1_numeric='616',
            country_code_ioc='POL',
            capitals=['Warsaw'],
            region='Europe',
            subregion='Central Europe',
            top_level_domains=['.pl'],
            calling_codes=['+48'],
            bordering_countries_iso3166_1_alpha_3=['BLR', 'CZE', 'DEU', 'LTU', 'RUS', 'SVK', 'UKR'],
            area_in_square_kilometers=312679.0,
            latitude=52.0,
            longitude=20.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Polish',
            demonym_in_english_male='Polish',
            alternative_spellings=['PL', 'Republic of Poland', 'Rzeczpospolita Polska'],
        ))
        
        languages_for_PT: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("por"):
            languages_for_PT.append(language_utilities.get_language_from_code_iso639_3("por"))
        result.append(Country(
            'Portugal',
            'Portuguese Republic',
            'PT',
            'PRT',
            flag_emoji='🇵🇹',
            languages=languages_for_PT,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='620',
            country_code_ioc='POR',
            capitals=['Lisbon'],
            region='Europe',
            subregion='Southern Europe',
            top_level_domains=['.pt'],
            calling_codes=['+351'],
            bordering_countries_iso3166_1_alpha_3=['ESP'],
            area_in_square_kilometers=92090.0,
            latitude=39.5,
            longitude=-8.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Portuguese',
            demonym_in_english_male='Portuguese',
            alternative_spellings=['PT', 'Portuguesa', 'Portuguese Republic', 'República Portuguesa'],
        ))
        
        languages_for_QA: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_QA.append(language_utilities.get_language_from_code_iso639_3("ara"))
        result.append(Country(
            'Qatar',
            'State of Qatar',
            'QA',
            'QAT',
            flag_emoji='🇶🇦',
            languages=languages_for_QA,
            currencies=[Currency('QAR', 'Qatari riyal', 'ر.ق')],
            country_code_iso3166_1_numeric='634',
            country_code_ioc='QAT',
            capitals=['Doha'],
            region='Asia',
            subregion='Western Asia',
            top_level_domains=['.qa', 'قطر.'],
            calling_codes=['+974'],
            bordering_countries_iso3166_1_alpha_3=['SAU'],
            area_in_square_kilometers=11586.0,
            latitude=25.5,
            longitude=51.25,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Qatari',
            demonym_in_english_male='Qatari',
            alternative_spellings=['QA', 'State of Qatar', 'Dawlat Qaṭar'],
        ))
        
        languages_for_RO: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ron"):
            languages_for_RO.append(language_utilities.get_language_from_code_iso639_3("ron"))
        result.append(Country(
            'Romania',
            'Romania',
            'RO',
            'ROU',
            flag_emoji='🇷🇴',
            languages=languages_for_RO,
            currencies=[Currency('RON', 'Romanian leu', 'lei')],
            country_code_iso3166_1_numeric='642',
            country_code_ioc='ROU',
            capitals=['Bucharest'],
            region='Europe',
            subregion='Southeast Europe',
            top_level_domains=['.ro'],
            calling_codes=['+40'],
            bordering_countries_iso3166_1_alpha_3=['BGR', 'HUN', 'MDA', 'SRB', 'UKR'],
            area_in_square_kilometers=238391.0,
            latitude=46.0,
            longitude=25.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Romanian',
            demonym_in_english_male='Romanian',
            alternative_spellings=['RO', 'Rumania', 'Roumania', 'România'],
        ))
        
        languages_for_RU: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("rus"):
            languages_for_RU.append(language_utilities.get_language_from_code_iso639_3("rus"))
        result.append(Country(
            'Russia',
            'Russian Federation',
            'RU',
            'RUS',
            flag_emoji='🇷🇺',
            languages=languages_for_RU,
            currencies=[Currency('RUB', 'Russian ruble', '₽')],
            country_code_iso3166_1_numeric='643',
            country_code_ioc='RUS',
            capitals=['Moscow'],
            region='Europe',
            subregion='Eastern Europe',
            top_level_domains=['.ru', '.su', '.рф'],
            calling_codes=['+73', '+74', '+75', '+78', '+79'],
            bordering_countries_iso3166_1_alpha_3=['AZE', 'BLR', 'CHN', 'EST', 'FIN', 'GEO', 'KAZ', 'PRK', 'LVA', 'LTU', 'MNG', 'NOR', 'POL', 'UKR'],
            area_in_square_kilometers=17098242.0,
            latitude=60.0,
            longitude=100.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Russian',
            demonym_in_english_male='Russian',
            alternative_spellings=['RU', 'Russian Federation', 'Российская Федерация'],
        ))
        
        languages_for_RW: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_RW.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_RW.append(language_utilities.get_language_from_code_iso639_3("fra"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("kin"):
            languages_for_RW.append(language_utilities.get_language_from_code_iso639_3("kin"))
        result.append(Country(
            'Rwanda',
            'Republic of Rwanda',
            'RW',
            'RWA',
            flag_emoji='🇷🇼',
            languages=languages_for_RW,
            currencies=[Currency('RWF', 'Rwandan franc', 'Fr')],
            country_code_iso3166_1_numeric='646',
            country_code_ioc='RWA',
            capitals=['Kigali'],
            region='Africa',
            subregion='Eastern Africa',
            top_level_domains=['.rw'],
            calling_codes=['+250'],
            bordering_countries_iso3166_1_alpha_3=['BDI', 'COD', 'TZA', 'UGA'],
            area_in_square_kilometers=26338.0,
            latitude=-2.0,
            longitude=30.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Rwandan',
            demonym_in_english_male='Rwandan',
            alternative_spellings=['RW', 'Republic of Rwanda', "Repubulika y'u Rwanda", 'République du Rwanda'],
        ))
        
        languages_for_KN: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_KN.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Saint Kitts and Nevis',
            'Federation of Saint Christopher and Nevis',
            'KN',
            'KNA',
            flag_emoji='🇰🇳',
            languages=languages_for_KN,
            currencies=[Currency('XCD', 'Eastern Caribbean dollar', '$')],
            country_code_iso3166_1_numeric='659',
            country_code_ioc='SKN',
            capitals=['Basseterre'],
            region='Americas',
            subregion='Caribbean',
            top_level_domains=['.kn'],
            calling_codes=['+1869'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=261.0,
            latitude=17.33333333,
            longitude=-62.75,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Kittitian or Nevisian',
            demonym_in_english_male='Kittitian or Nevisian',
            alternative_spellings=['KN', 'Federation of Saint Christopher and Nevis'],
        ))
        
        languages_for_LC: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_LC.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Saint Lucia',
            'Saint Lucia',
            'LC',
            'LCA',
            flag_emoji='🇱🇨',
            languages=languages_for_LC,
            currencies=[Currency('XCD', 'Eastern Caribbean dollar', '$')],
            country_code_iso3166_1_numeric='662',
            country_code_ioc='LCA',
            capitals=['Castries'],
            region='Americas',
            subregion='Caribbean',
            top_level_domains=['.lc'],
            calling_codes=['+1758'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=616.0,
            latitude=13.88333333,
            longitude=-60.96666666,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Saint Lucian',
            demonym_in_english_male='Saint Lucian',
            alternative_spellings=['LC'],
        ))
        
        languages_for_VC: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_VC.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Saint Vincent and the Grenadines',
            'Saint Vincent and the Grenadines',
            'VC',
            'VCT',
            flag_emoji='🇻🇨',
            languages=languages_for_VC,
            currencies=[Currency('XCD', 'Eastern Caribbean dollar', '$')],
            country_code_iso3166_1_numeric='670',
            country_code_ioc='VIN',
            capitals=['Kingstown'],
            region='Americas',
            subregion='Caribbean',
            top_level_domains=['.vc'],
            calling_codes=['+1784'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=389.0,
            latitude=13.25,
            longitude=-61.2,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Saint Vincentian',
            demonym_in_english_male='Saint Vincentian',
            alternative_spellings=['VC'],
        ))
        
        languages_for_WS: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_WS.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("smo"):
            languages_for_WS.append(language_utilities.get_language_from_code_iso639_3("smo"))
        result.append(Country(
            'Samoa',
            'Independent State of Samoa',
            'WS',
            'WSM',
            flag_emoji='🇼🇸',
            languages=languages_for_WS,
            currencies=[Currency('WST', 'Samoan tālā', 'T')],
            country_code_iso3166_1_numeric='882',
            country_code_ioc='SAM',
            capitals=['Apia'],
            region='Oceania',
            subregion='Polynesia',
            top_level_domains=['.ws'],
            calling_codes=['+685'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=2842.0,
            latitude=-13.58333333,
            longitude=-172.33333333,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Samoan',
            demonym_in_english_male='Samoan',
            alternative_spellings=['WS', 'Independent State of Samoa', 'Malo Saʻoloto Tutoʻatasi o Sāmoa'],
        ))
        
        languages_for_SM: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ita"):
            languages_for_SM.append(language_utilities.get_language_from_code_iso639_3("ita"))
        result.append(Country(
            'San Marino',
            'Most Serene Republic of San Marino',
            'SM',
            'SMR',
            flag_emoji='🇸🇲',
            languages=languages_for_SM,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='674',
            country_code_ioc='SMR',
            capitals=['City of San Marino'],
            region='Europe',
            subregion='Southern Europe',
            top_level_domains=['.sm'],
            calling_codes=['+378'],
            bordering_countries_iso3166_1_alpha_3=['ITA'],
            area_in_square_kilometers=61.0,
            latitude=43.76666666,
            longitude=12.41666666,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Sammarinese',
            demonym_in_english_male='Sammarinese',
            alternative_spellings=['SM', 'Republic of San Marino', 'Repubblica di San Marino'],
        ))
        
        languages_for_SA: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_SA.append(language_utilities.get_language_from_code_iso639_3("ara"))
        result.append(Country(
            'Saudi Arabia',
            'Kingdom of Saudi Arabia',
            'SA',
            'SAU',
            flag_emoji='🇸🇦',
            languages=languages_for_SA,
            currencies=[Currency('SAR', 'Saudi riyal', 'ر.س')],
            country_code_iso3166_1_numeric='682',
            country_code_ioc='KSA',
            capitals=['Riyadh'],
            region='Asia',
            subregion='Western Asia',
            top_level_domains=['.sa', '.السعودية'],
            calling_codes=['+966'],
            bordering_countries_iso3166_1_alpha_3=['IRQ', 'JOR', 'KWT', 'OMN', 'QAT', 'ARE', 'YEM'],
            area_in_square_kilometers=2149690.0,
            latitude=25.0,
            longitude=45.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Saudi Arabian',
            demonym_in_english_male='Saudi Arabian',
            alternative_spellings=['Saudi', 'SA', 'Kingdom of Saudi Arabia', 'Al-Mamlakah al-‘Arabiyyah as-Su‘ūdiyyah'],
        ))
        
        languages_for_SN: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_SN.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'Senegal',
            'Republic of Senegal',
            'SN',
            'SEN',
            flag_emoji='🇸🇳',
            languages=languages_for_SN,
            currencies=[Currency('XOF', 'West African CFA franc', 'Fr')],
            country_code_iso3166_1_numeric='686',
            country_code_ioc='SEN',
            capitals=['Dakar'],
            region='Africa',
            subregion='Western Africa',
            top_level_domains=['.sn'],
            calling_codes=['+221'],
            bordering_countries_iso3166_1_alpha_3=['GMB', 'GIN', 'GNB', 'MLI', 'MRT'],
            area_in_square_kilometers=196722.0,
            latitude=14.0,
            longitude=-14.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Senegalese',
            demonym_in_english_male='Senegalese',
            alternative_spellings=['SN', 'Republic of Senegal', 'République du Sénégal'],
        ))
        
        languages_for_RS: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("srp"):
            languages_for_RS.append(language_utilities.get_language_from_code_iso639_3("srp"))
        result.append(Country(
            'Serbia',
            'Republic of Serbia',
            'RS',
            'SRB',
            flag_emoji='🇷🇸',
            languages=languages_for_RS,
            currencies=[Currency('RSD', 'Serbian dinar', 'дин.')],
            country_code_iso3166_1_numeric='688',
            country_code_ioc='SRB',
            capitals=['Belgrade'],
            region='Europe',
            subregion='Southeast Europe',
            top_level_domains=['.rs', '.срб'],
            calling_codes=['+381'],
            bordering_countries_iso3166_1_alpha_3=['BIH', 'BGR', 'HRV', 'HUN', 'UNK', 'MKD', 'MNE', 'ROU'],
            area_in_square_kilometers=88361.0,
            latitude=44.0,
            longitude=21.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Serbian',
            demonym_in_english_male='Serbian',
            alternative_spellings=['RS', 'Srbija', 'Republika Srbija', 'Србија', 'Република Србија', 'Republic of Serbia'],
        ))
        
        languages_for_SC: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("crs"):
            languages_for_SC.append(language_utilities.get_language_from_code_iso639_3("crs"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_SC.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_SC.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'Seychelles',
            'Republic of Seychelles',
            'SC',
            'SYC',
            flag_emoji='🇸🇨',
            languages=languages_for_SC,
            currencies=[Currency('SCR', 'Seychellois rupee', '₨')],
            country_code_iso3166_1_numeric='690',
            country_code_ioc='SEY',
            capitals=['Victoria'],
            region='Africa',
            subregion='Eastern Africa',
            top_level_domains=['.sc'],
            calling_codes=['+248'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=452.0,
            latitude=-4.58333333,
            longitude=55.66666666,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Seychellois',
            demonym_in_english_male='Seychellois',
            alternative_spellings=['SC', 'Republic of Seychelles', 'Repiblik Sesel', 'République des Seychelles'],
        ))
        
        languages_for_SL: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_SL.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Sierra Leone',
            'Republic of Sierra Leone',
            'SL',
            'SLE',
            flag_emoji='🇸🇱',
            languages=languages_for_SL,
            currencies=[Currency('SLL', 'Sierra Leonean leone', 'Le')],
            country_code_iso3166_1_numeric='694',
            country_code_ioc='SLE',
            capitals=['Freetown'],
            region='Africa',
            subregion='Western Africa',
            top_level_domains=['.sl'],
            calling_codes=['+232'],
            bordering_countries_iso3166_1_alpha_3=['GIN', 'LBR'],
            area_in_square_kilometers=71740.0,
            latitude=8.5,
            longitude=-11.5,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Sierra Leonean',
            demonym_in_english_male='Sierra Leonean',
            alternative_spellings=['SL', 'Republic of Sierra Leone'],
        ))
        
        languages_for_SG: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_SG.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("msa"):
            languages_for_SG.append(language_utilities.get_language_from_code_iso639_3("msa"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tam"):
            languages_for_SG.append(language_utilities.get_language_from_code_iso639_3("tam"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("zho"):
            languages_for_SG.append(language_utilities.get_language_from_code_iso639_3("zho"))
        result.append(Country(
            'Singapore',
            'Republic of Singapore',
            'SG',
            'SGP',
            flag_emoji='🇸🇬',
            languages=languages_for_SG,
            currencies=[Currency('SGD', 'Singapore dollar', '$')],
            country_code_iso3166_1_numeric='702',
            country_code_ioc='SGP',
            capitals=['Singapore'],
            region='Asia',
            subregion='South-Eastern Asia',
            top_level_domains=['.sg', '.新加坡', '.சிங்கப்பூர்'],
            calling_codes=['+65'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=710.0,
            latitude=1.36666666,
            longitude=103.8,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Singaporean',
            demonym_in_english_male='Singaporean',
            alternative_spellings=['SG', 'Singapura', 'Republik Singapura', '新加坡共和国'],
        ))
        
        languages_for_SK: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("slk"):
            languages_for_SK.append(language_utilities.get_language_from_code_iso639_3("slk"))
        result.append(Country(
            'Slovakia',
            'Slovak Republic',
            'SK',
            'SVK',
            flag_emoji='🇸🇰',
            languages=languages_for_SK,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='703',
            country_code_ioc='SVK',
            capitals=['Bratislava'],
            region='Europe',
            subregion='Central Europe',
            top_level_domains=['.sk'],
            calling_codes=['+421'],
            bordering_countries_iso3166_1_alpha_3=['AUT', 'CZE', 'HUN', 'POL', 'UKR'],
            area_in_square_kilometers=49037.0,
            latitude=48.66666666,
            longitude=19.5,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Slovak',
            demonym_in_english_male='Slovak',
            alternative_spellings=['SK', 'Slovak Republic', 'Slovenská republika'],
        ))
        
        languages_for_SI: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("slv"):
            languages_for_SI.append(language_utilities.get_language_from_code_iso639_3("slv"))
        result.append(Country(
            'Slovenia',
            'Republic of Slovenia',
            'SI',
            'SVN',
            flag_emoji='🇸🇮',
            languages=languages_for_SI,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='705',
            country_code_ioc='SLO',
            capitals=['Ljubljana'],
            region='Europe',
            subregion='Central Europe',
            top_level_domains=['.si'],
            calling_codes=['+386'],
            bordering_countries_iso3166_1_alpha_3=['AUT', 'HRV', 'ITA', 'HUN'],
            area_in_square_kilometers=20273.0,
            latitude=46.11666666,
            longitude=14.81666666,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Slovene',
            demonym_in_english_male='Slovene',
            alternative_spellings=['SI', 'Republic of Slovenia', 'Republika Slovenija'],
        ))
        
        languages_for_SB: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_SB.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Solomon Islands',
            'Solomon Islands',
            'SB',
            'SLB',
            flag_emoji='🇸🇧',
            languages=languages_for_SB,
            currencies=[Currency('SBD', 'Solomon Islands dollar', '$')],
            country_code_iso3166_1_numeric='090',
            country_code_ioc='SOL',
            capitals=['Honiara'],
            region='Oceania',
            subregion='Melanesia',
            top_level_domains=['.sb'],
            calling_codes=['+677'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=28896.0,
            latitude=-8.0,
            longitude=159.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Solomon Islander',
            demonym_in_english_male='Solomon Islander',
            alternative_spellings=['SB'],
        ))
        
        languages_for_SO: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_SO.append(language_utilities.get_language_from_code_iso639_3("ara"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("som"):
            languages_for_SO.append(language_utilities.get_language_from_code_iso639_3("som"))
        result.append(Country(
            'Somalia',
            'Federal Republic of Somalia',
            'SO',
            'SOM',
            flag_emoji='🇸🇴',
            languages=languages_for_SO,
            currencies=[Currency('SOS', 'Somali shilling', 'Sh')],
            country_code_iso3166_1_numeric='706',
            country_code_ioc='SOM',
            capitals=['Mogadishu'],
            region='Africa',
            subregion='Eastern Africa',
            top_level_domains=['.so'],
            calling_codes=['+252'],
            bordering_countries_iso3166_1_alpha_3=['DJI', 'ETH', 'KEN'],
            area_in_square_kilometers=637657.0,
            latitude=10.0,
            longitude=49.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Somali',
            demonym_in_english_male='Somali',
            alternative_spellings=['SO', 'aṣ-Ṣūmāl', 'Federal Republic of Somalia', 'Jamhuuriyadda Federaalka Soomaaliya', 'Jumhūriyyat aṣ-Ṣūmāl al-Fiderāliyya'],
        ))
        
        languages_for_ZA: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("afr"):
            languages_for_ZA.append(language_utilities.get_language_from_code_iso639_3("afr"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_ZA.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("nbl"):
            languages_for_ZA.append(language_utilities.get_language_from_code_iso639_3("nbl"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("nso"):
            languages_for_ZA.append(language_utilities.get_language_from_code_iso639_3("nso"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("sot"):
            languages_for_ZA.append(language_utilities.get_language_from_code_iso639_3("sot"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ssw"):
            languages_for_ZA.append(language_utilities.get_language_from_code_iso639_3("ssw"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tsn"):
            languages_for_ZA.append(language_utilities.get_language_from_code_iso639_3("tsn"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tso"):
            languages_for_ZA.append(language_utilities.get_language_from_code_iso639_3("tso"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ven"):
            languages_for_ZA.append(language_utilities.get_language_from_code_iso639_3("ven"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("xho"):
            languages_for_ZA.append(language_utilities.get_language_from_code_iso639_3("xho"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("zul"):
            languages_for_ZA.append(language_utilities.get_language_from_code_iso639_3("zul"))
        result.append(Country(
            'South Africa',
            'Republic of South Africa',
            'ZA',
            'ZAF',
            flag_emoji='🇿🇦',
            languages=languages_for_ZA,
            currencies=[Currency('ZAR', 'South African rand', 'R')],
            country_code_iso3166_1_numeric='710',
            country_code_ioc='RSA',
            capitals=['Pretoria', 'Bloemfontein', 'Cape Town'],
            region='Africa',
            subregion='Southern Africa',
            top_level_domains=['.za'],
            calling_codes=['+27'],
            bordering_countries_iso3166_1_alpha_3=['BWA', 'LSO', 'MOZ', 'NAM', 'SWZ', 'ZWE'],
            area_in_square_kilometers=1221037.0,
            latitude=-29.0,
            longitude=24.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='South African',
            demonym_in_english_male='South African',
            alternative_spellings=['ZA', 'RSA', 'Suid-Afrika', 'Republic of South Africa'],
        ))
        
        languages_for_KR: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("kor"):
            languages_for_KR.append(language_utilities.get_language_from_code_iso639_3("kor"))
        result.append(Country(
            'South Korea',
            'Republic of Korea',
            'KR',
            'KOR',
            flag_emoji='🇰🇷',
            languages=languages_for_KR,
            currencies=[Currency('KRW', 'South Korean won', '₩')],
            country_code_iso3166_1_numeric='410',
            country_code_ioc='KOR',
            capitals=['Seoul'],
            region='Asia',
            subregion='Eastern Asia',
            top_level_domains=['.kr', '.한국'],
            calling_codes=['+82'],
            bordering_countries_iso3166_1_alpha_3=['PRK'],
            area_in_square_kilometers=100210.0,
            latitude=37.0,
            longitude=127.5,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='South Korean',
            demonym_in_english_male='South Korean',
            alternative_spellings=['KR', 'Korea, Republic of', 'Republic of Korea', '남한', '남조선'],
        ))
        
        languages_for_SS: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_SS.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'South Sudan',
            'Republic of South Sudan',
            'SS',
            'SSD',
            flag_emoji='🇸🇸',
            languages=languages_for_SS,
            currencies=[Currency('SSP', 'South Sudanese pound', '£')],
            country_code_iso3166_1_numeric='728',
            country_code_ioc='',
            capitals=['Juba'],
            region='Africa',
            subregion='Middle Africa',
            top_level_domains=['.ss'],
            calling_codes=['+211'],
            bordering_countries_iso3166_1_alpha_3=['CAF', 'COD', 'ETH', 'KEN', 'SDN', 'UGA'],
            area_in_square_kilometers=619745.0,
            latitude=7.0,
            longitude=30.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='South Sudanese',
            demonym_in_english_male='South Sudanese',
            alternative_spellings=['SS'],
        ))
        
        languages_for_ES: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_ES.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Spain',
            'Kingdom of Spain',
            'ES',
            'ESP',
            flag_emoji='🇪🇸',
            languages=languages_for_ES,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='724',
            country_code_ioc='ESP',
            capitals=['Madrid'],
            region='Europe',
            subregion='Southern Europe',
            top_level_domains=['.es'],
            calling_codes=['+34'],
            bordering_countries_iso3166_1_alpha_3=['AND', 'FRA', 'GIB', 'PRT', 'MAR'],
            area_in_square_kilometers=505992.0,
            latitude=40.0,
            longitude=-4.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Spanish',
            demonym_in_english_male='Spanish',
            alternative_spellings=['ES', 'Kingdom of Spain', 'Reino de España'],
        ))
        
        languages_for_LK: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("sin"):
            languages_for_LK.append(language_utilities.get_language_from_code_iso639_3("sin"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tam"):
            languages_for_LK.append(language_utilities.get_language_from_code_iso639_3("tam"))
        result.append(Country(
            'Sri Lanka',
            'Democratic Socialist Republic of Sri Lanka',
            'LK',
            'LKA',
            flag_emoji='🇱🇰',
            languages=languages_for_LK,
            currencies=[Currency('LKR', 'Sri Lankan rupee', 'Rs රු')],
            country_code_iso3166_1_numeric='144',
            country_code_ioc='SRI',
            capitals=['Colombo'],
            region='Asia',
            subregion='Southern Asia',
            top_level_domains=['.lk', '.இலங்கை', '.ලංකා'],
            calling_codes=['+94'],
            bordering_countries_iso3166_1_alpha_3=['IND'],
            area_in_square_kilometers=65610.0,
            latitude=7.0,
            longitude=81.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Sri Lankan',
            demonym_in_english_male='Sri Lankan',
            alternative_spellings=['LK', 'ilaṅkai', 'Democratic Socialist Republic of Sri Lanka'],
        ))
        
        languages_for_SD: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_SD.append(language_utilities.get_language_from_code_iso639_3("ara"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_SD.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Sudan',
            'Republic of the Sudan',
            'SD',
            'SDN',
            flag_emoji='🇸🇩',
            languages=languages_for_SD,
            currencies=[Currency('SDG', 'Sudanese pound', 'PT')],
            country_code_iso3166_1_numeric='729',
            country_code_ioc='SUD',
            capitals=['Khartoum'],
            region='Africa',
            subregion='Northern Africa',
            top_level_domains=['.sd'],
            calling_codes=['+249'],
            bordering_countries_iso3166_1_alpha_3=['CAF', 'TCD', 'EGY', 'ERI', 'ETH', 'LBY', 'SSD'],
            area_in_square_kilometers=1886068.0,
            latitude=15.0,
            longitude=30.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Sudanese',
            demonym_in_english_male='Sudanese',
            alternative_spellings=['SD', 'Republic of the Sudan', 'Jumhūrīyat as-Sūdān'],
        ))
        
        languages_for_SR: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("nld"):
            languages_for_SR.append(language_utilities.get_language_from_code_iso639_3("nld"))
        result.append(Country(
            'Suriname',
            'Republic of Suriname',
            'SR',
            'SUR',
            flag_emoji='🇸🇷',
            languages=languages_for_SR,
            currencies=[Currency('SRD', 'Surinamese dollar', '$')],
            country_code_iso3166_1_numeric='740',
            country_code_ioc='SUR',
            capitals=['Paramaribo'],
            region='Americas',
            subregion='South America',
            top_level_domains=['.sr'],
            calling_codes=['+597'],
            bordering_countries_iso3166_1_alpha_3=['BRA', 'GUF', 'GUY'],
            area_in_square_kilometers=163820.0,
            latitude=4.0,
            longitude=-56.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Surinamer',
            demonym_in_english_male='Surinamer',
            alternative_spellings=['SR', 'Sarnam', 'Sranangron', 'Republic of Suriname', 'Republiek Suriname'],
        ))
        
        languages_for_SE: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("swe"):
            languages_for_SE.append(language_utilities.get_language_from_code_iso639_3("swe"))
        result.append(Country(
            'Sweden',
            'Kingdom of Sweden',
            'SE',
            'SWE',
            flag_emoji='🇸🇪',
            languages=languages_for_SE,
            currencies=[Currency('SEK', 'Swedish krona', 'kr')],
            country_code_iso3166_1_numeric='752',
            country_code_ioc='SWE',
            capitals=['Stockholm'],
            region='Europe',
            subregion='Northern Europe',
            top_level_domains=['.se'],
            calling_codes=['+46'],
            bordering_countries_iso3166_1_alpha_3=['FIN', 'NOR'],
            area_in_square_kilometers=450295.0,
            latitude=62.0,
            longitude=15.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Swedish',
            demonym_in_english_male='Swedish',
            alternative_spellings=['SE', 'Kingdom of Sweden', 'Konungariket Sverige'],
        ))
        
        languages_for_CH: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_CH.append(language_utilities.get_language_from_code_iso639_3("fra"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("deu"):
            languages_for_CH.append(language_utilities.get_language_from_code_iso639_3("deu"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ita"):
            languages_for_CH.append(language_utilities.get_language_from_code_iso639_3("ita"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("roh"):
            languages_for_CH.append(language_utilities.get_language_from_code_iso639_3("roh"))
        result.append(Country(
            'Switzerland',
            'Swiss Confederation',
            'CH',
            'CHE',
            flag_emoji='🇨🇭',
            languages=languages_for_CH,
            currencies=[Currency('CHF', 'Swiss franc', 'Fr.')],
            country_code_iso3166_1_numeric='756',
            country_code_ioc='SUI',
            capitals=['Bern'],
            region='Europe',
            subregion='Western Europe',
            top_level_domains=['.ch'],
            calling_codes=['+41'],
            bordering_countries_iso3166_1_alpha_3=['AUT', 'FRA', 'ITA', 'LIE', 'DEU'],
            area_in_square_kilometers=41284.0,
            latitude=47.0,
            longitude=8.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Swiss',
            demonym_in_english_male='Swiss',
            alternative_spellings=['CH', 'Swiss Confederation', 'Schweiz', 'Suisse', 'Svizzera', 'Svizra'],
        ))
        
        languages_for_SY: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_SY.append(language_utilities.get_language_from_code_iso639_3("ara"))
        result.append(Country(
            'Syria',
            'Syrian Arab Republic',
            'SY',
            'SYR',
            flag_emoji='🇸🇾',
            languages=languages_for_SY,
            currencies=[Currency('SYP', 'Syrian pound', '£')],
            country_code_iso3166_1_numeric='760',
            country_code_ioc='SYR',
            capitals=['Damascus'],
            region='Asia',
            subregion='Western Asia',
            top_level_domains=['.sy', 'سوريا.'],
            calling_codes=['+963'],
            bordering_countries_iso3166_1_alpha_3=['IRQ', 'ISR', 'JOR', 'LBN', 'TUR'],
            area_in_square_kilometers=185180.0,
            latitude=35.0,
            longitude=38.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Syrian',
            demonym_in_english_male='Syrian',
            alternative_spellings=['SY', 'Syrian Arab Republic', 'Al-Jumhūrīyah Al-ʻArabīyah As-Sūrīyah'],
        ))
        
        languages_for_ST: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("por"):
            languages_for_ST.append(language_utilities.get_language_from_code_iso639_3("por"))
        result.append(Country(
            'São Tomé and Príncipe',
            'Democratic Republic of São Tomé and Príncipe',
            'ST',
            'STP',
            flag_emoji='🇸🇹',
            languages=languages_for_ST,
            currencies=[Currency('STN', 'São Tomé and Príncipe dobra', 'Db')],
            country_code_iso3166_1_numeric='678',
            country_code_ioc='STP',
            capitals=['São Tomé'],
            region='Africa',
            subregion='Middle Africa',
            top_level_domains=['.st'],
            calling_codes=['+239'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=964.0,
            latitude=1.0,
            longitude=7.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Sao Tomean',
            demonym_in_english_male='Sao Tomean',
            alternative_spellings=['ST', 'Democratic Republic of São Tomé and Príncipe', 'Sao Tome and Principe', 'República Democrática de São Tomé e Príncipe'],
        ))
        
        languages_for_TJ: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("rus"):
            languages_for_TJ.append(language_utilities.get_language_from_code_iso639_3("rus"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tgk"):
            languages_for_TJ.append(language_utilities.get_language_from_code_iso639_3("tgk"))
        result.append(Country(
            'Tajikistan',
            'Republic of Tajikistan',
            'TJ',
            'TJK',
            flag_emoji='🇹🇯',
            languages=languages_for_TJ,
            currencies=[Currency('TJS', 'Tajikistani somoni', 'ЅМ')],
            country_code_iso3166_1_numeric='762',
            country_code_ioc='TJK',
            capitals=['Dushanbe'],
            region='Asia',
            subregion='Central Asia',
            top_level_domains=['.tj'],
            calling_codes=['+992'],
            bordering_countries_iso3166_1_alpha_3=['AFG', 'CHN', 'KGZ', 'UZB'],
            area_in_square_kilometers=143100.0,
            latitude=39.0,
            longitude=71.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Tadzhik',
            demonym_in_english_male='Tadzhik',
            alternative_spellings=['TJ', 'Toçikiston', 'Republic of Tajikistan', 'Ҷумҳурии Тоҷикистон', 'Çumhuriyi Toçikiston'],
        ))
        
        languages_for_TZ: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_TZ.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("swa"):
            languages_for_TZ.append(language_utilities.get_language_from_code_iso639_3("swa"))
        result.append(Country(
            'Tanzania',
            'United Republic of Tanzania',
            'TZ',
            'TZA',
            flag_emoji='🇹🇿',
            languages=languages_for_TZ,
            currencies=[Currency('TZS', 'Tanzanian shilling', 'Sh')],
            country_code_iso3166_1_numeric='834',
            country_code_ioc='TAN',
            capitals=['Dodoma'],
            region='Africa',
            subregion='Eastern Africa',
            top_level_domains=['.tz'],
            calling_codes=['+255'],
            bordering_countries_iso3166_1_alpha_3=['BDI', 'COD', 'KEN', 'MWI', 'MOZ', 'RWA', 'UGA', 'ZMB'],
            area_in_square_kilometers=945087.0,
            latitude=-6.0,
            longitude=35.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Tanzanian',
            demonym_in_english_male='Tanzanian',
            alternative_spellings=['TZ', 'Tanzania, United Republic of', 'United Republic of Tanzania', 'Jamhuri ya Muungano wa Tanzania'],
        ))
        
        languages_for_TH: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tha"):
            languages_for_TH.append(language_utilities.get_language_from_code_iso639_3("tha"))
        result.append(Country(
            'Thailand',
            'Kingdom of Thailand',
            'TH',
            'THA',
            flag_emoji='🇹🇭',
            languages=languages_for_TH,
            currencies=[Currency('THB', 'Thai baht', '฿')],
            country_code_iso3166_1_numeric='764',
            country_code_ioc='THA',
            capitals=['Bangkok'],
            region='Asia',
            subregion='South-Eastern Asia',
            top_level_domains=['.th', '.ไทย'],
            calling_codes=['+66'],
            bordering_countries_iso3166_1_alpha_3=['MMR', 'KHM', 'LAO', 'MYS'],
            area_in_square_kilometers=513120.0,
            latitude=15.0,
            longitude=100.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Thai',
            demonym_in_english_male='Thai',
            alternative_spellings=['TH', 'Prathet', 'Thai', 'Kingdom of Thailand', 'ราชอาณาจักรไทย', 'Ratcha Anachak Thai'],
        ))
        
        languages_for_TL: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("por"):
            languages_for_TL.append(language_utilities.get_language_from_code_iso639_3("por"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tet"):
            languages_for_TL.append(language_utilities.get_language_from_code_iso639_3("tet"))
        result.append(Country(
            'Timor-Leste',
            'Democratic Republic of Timor-Leste',
            'TL',
            'TLS',
            flag_emoji='🇹🇱',
            languages=languages_for_TL,
            currencies=[Currency('USD', 'United States dollar', '$')],
            country_code_iso3166_1_numeric='626',
            country_code_ioc='TLS',
            capitals=['Dili'],
            region='Asia',
            subregion='South-Eastern Asia',
            top_level_domains=['.tl'],
            calling_codes=['+670'],
            bordering_countries_iso3166_1_alpha_3=['IDN'],
            area_in_square_kilometers=14874.0,
            latitude=-8.83333333,
            longitude=125.91666666,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='East Timorese',
            demonym_in_english_male='East Timorese',
            alternative_spellings=['TL', 'East Timor', 'Timor', 'Democratic Republic of Timor-Leste', 'República Democrática de Timor-Leste', 'Repúblika Demokrátika Timór-Leste', "Timór Lorosa'e", 'Timor Lorosae'],
        ))
        
        languages_for_TG: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_TG.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'Togo',
            'Togolese Republic',
            'TG',
            'TGO',
            flag_emoji='🇹🇬',
            languages=languages_for_TG,
            currencies=[Currency('XOF', 'West African CFA franc', 'Fr')],
            country_code_iso3166_1_numeric='768',
            country_code_ioc='TOG',
            capitals=['Lomé'],
            region='Africa',
            subregion='Western Africa',
            top_level_domains=['.tg'],
            calling_codes=['+228'],
            bordering_countries_iso3166_1_alpha_3=['BEN', 'BFA', 'GHA'],
            area_in_square_kilometers=56785.0,
            latitude=8.0,
            longitude=1.16666666,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Togolese',
            demonym_in_english_male='Togolese',
            alternative_spellings=['TG', 'Togolese', 'Togolese Republic', 'République Togolaise'],
        ))
        
        languages_for_TO: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_TO.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ton"):
            languages_for_TO.append(language_utilities.get_language_from_code_iso639_3("ton"))
        result.append(Country(
            'Tonga',
            'Kingdom of Tonga',
            'TO',
            'TON',
            flag_emoji='🇹🇴',
            languages=languages_for_TO,
            currencies=[Currency('TOP', 'Tongan paʻanga', 'T$')],
            country_code_iso3166_1_numeric='776',
            country_code_ioc='TGA',
            capitals=["Nuku'alofa"],
            region='Oceania',
            subregion='Polynesia',
            top_level_domains=['.to'],
            calling_codes=['+676'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=747.0,
            latitude=-20.0,
            longitude=-175.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Tongan',
            demonym_in_english_male='Tongan',
            alternative_spellings=['TO'],
        ))
        
        languages_for_TT: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_TT.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Trinidad and Tobago',
            'Republic of Trinidad and Tobago',
            'TT',
            'TTO',
            flag_emoji='🇹🇹',
            languages=languages_for_TT,
            currencies=[Currency('TTD', 'Trinidad and Tobago dollar', '$')],
            country_code_iso3166_1_numeric='780',
            country_code_ioc='TTO',
            capitals=['Port of Spain'],
            region='Americas',
            subregion='Caribbean',
            top_level_domains=['.tt'],
            calling_codes=['+1868'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=5130.0,
            latitude=11.0,
            longitude=-61.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Trinidadian',
            demonym_in_english_male='Trinidadian',
            alternative_spellings=['TT', 'Republic of Trinidad and Tobago'],
        ))
        
        languages_for_TN: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_TN.append(language_utilities.get_language_from_code_iso639_3("ara"))
        result.append(Country(
            'Tunisia',
            'Tunisian Republic',
            'TN',
            'TUN',
            flag_emoji='🇹🇳',
            languages=languages_for_TN,
            currencies=[Currency('TND', 'Tunisian dinar', 'د.ت')],
            country_code_iso3166_1_numeric='788',
            country_code_ioc='TUN',
            capitals=['Tunis'],
            region='Africa',
            subregion='Northern Africa',
            top_level_domains=['.tn'],
            calling_codes=['+216'],
            bordering_countries_iso3166_1_alpha_3=['DZA', 'LBY'],
            area_in_square_kilometers=163610.0,
            latitude=34.0,
            longitude=9.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Tunisian',
            demonym_in_english_male='Tunisian',
            alternative_spellings=['TN', 'Republic of Tunisia', 'al-Jumhūriyyah at-Tūnisiyyah'],
        ))
        
        languages_for_TM: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("rus"):
            languages_for_TM.append(language_utilities.get_language_from_code_iso639_3("rus"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tuk"):
            languages_for_TM.append(language_utilities.get_language_from_code_iso639_3("tuk"))
        result.append(Country(
            'Turkmenistan',
            'Turkmenistan',
            'TM',
            'TKM',
            flag_emoji='🇹🇲',
            languages=languages_for_TM,
            currencies=[Currency('TMT', 'Turkmenistan manat', 'm')],
            country_code_iso3166_1_numeric='795',
            country_code_ioc='TKM',
            capitals=['Ashgabat'],
            region='Asia',
            subregion='Central Asia',
            top_level_domains=['.tm'],
            calling_codes=['+993'],
            bordering_countries_iso3166_1_alpha_3=['AFG', 'IRN', 'KAZ', 'UZB'],
            area_in_square_kilometers=488100.0,
            latitude=40.0,
            longitude=60.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Turkmen',
            demonym_in_english_male='Turkmen',
            alternative_spellings=['TM'],
        ))
        
        languages_for_TV: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_TV.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tvl"):
            languages_for_TV.append(language_utilities.get_language_from_code_iso639_3("tvl"))
        result.append(Country(
            'Tuvalu',
            'Tuvalu',
            'TV',
            'TUV',
            flag_emoji='🇹🇻',
            languages=languages_for_TV,
            currencies=[Currency('AUD', 'Australian dollar', '$'), Currency('TVD', 'Tuvaluan dollar', '$')],
            country_code_iso3166_1_numeric='798',
            country_code_ioc='TUV',
            capitals=['Funafuti'],
            region='Oceania',
            subregion='Polynesia',
            top_level_domains=['.tv'],
            calling_codes=['+688'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=26.0,
            latitude=-8.0,
            longitude=178.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Tuvaluan',
            demonym_in_english_male='Tuvaluan',
            alternative_spellings=['TV'],
        ))
        
        languages_for_TR: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tur"):
            languages_for_TR.append(language_utilities.get_language_from_code_iso639_3("tur"))
        result.append(Country(
            'Türkiye',
            'Republic of Türkiye',
            'TR',
            'TUR',
            flag_emoji='🇹🇷',
            languages=languages_for_TR,
            currencies=[Currency('TRY', 'Turkish lira', '₺')],
            country_code_iso3166_1_numeric='792',
            country_code_ioc='TUR',
            capitals=['Ankara'],
            region='Asia',
            subregion='Western Asia',
            top_level_domains=['.tr'],
            calling_codes=['+90'],
            bordering_countries_iso3166_1_alpha_3=['ARM', 'AZE', 'BGR', 'GEO', 'GRC', 'IRN', 'IRQ', 'SYR'],
            area_in_square_kilometers=783562.0,
            latitude=39.0,
            longitude=35.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Turkish',
            demonym_in_english_male='Turkish',
            alternative_spellings=['TR', 'Turkiye', 'Republic of Turkey', 'Türkiye Cumhuriyeti'],
        ))
        
        languages_for_UG: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_UG.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("swa"):
            languages_for_UG.append(language_utilities.get_language_from_code_iso639_3("swa"))
        result.append(Country(
            'Uganda',
            'Republic of Uganda',
            'UG',
            'UGA',
            flag_emoji='🇺🇬',
            languages=languages_for_UG,
            currencies=[Currency('UGX', 'Ugandan shilling', 'Sh')],
            country_code_iso3166_1_numeric='800',
            country_code_ioc='UGA',
            capitals=['Kampala'],
            region='Africa',
            subregion='Eastern Africa',
            top_level_domains=['.ug'],
            calling_codes=['+256'],
            bordering_countries_iso3166_1_alpha_3=['COD', 'KEN', 'RWA', 'SSD', 'TZA'],
            area_in_square_kilometers=241550.0,
            latitude=1.0,
            longitude=32.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Ugandan',
            demonym_in_english_male='Ugandan',
            alternative_spellings=['UG', 'Republic of Uganda', 'Jamhuri ya Uganda'],
        ))
        
        languages_for_UA: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ukr"):
            languages_for_UA.append(language_utilities.get_language_from_code_iso639_3("ukr"))
        result.append(Country(
            'Ukraine',
            'Ukraine',
            'UA',
            'UKR',
            flag_emoji='🇺🇦',
            languages=languages_for_UA,
            currencies=[Currency('UAH', 'Ukrainian hryvnia', '₴')],
            country_code_iso3166_1_numeric='804',
            country_code_ioc='UKR',
            capitals=['Kyiv'],
            region='Europe',
            subregion='Eastern Europe',
            top_level_domains=['.ua', '.укр'],
            calling_codes=['+380'],
            bordering_countries_iso3166_1_alpha_3=['BLR', 'HUN', 'MDA', 'POL', 'ROU', 'RUS', 'SVK'],
            area_in_square_kilometers=603500.0,
            latitude=49.0,
            longitude=32.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Ukrainian',
            demonym_in_english_male='Ukrainian',
            alternative_spellings=['UA', 'Ukrayina'],
        ))
        
        languages_for_AE: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_AE.append(language_utilities.get_language_from_code_iso639_3("ara"))
        result.append(Country(
            'United Arab Emirates',
            'United Arab Emirates',
            'AE',
            'ARE',
            flag_emoji='🇦🇪',
            languages=languages_for_AE,
            currencies=[Currency('AED', 'United Arab Emirates dirham', 'د.إ')],
            country_code_iso3166_1_numeric='784',
            country_code_ioc='UAE',
            capitals=['Abu Dhabi'],
            region='Asia',
            subregion='Western Asia',
            top_level_domains=['.ae', 'امارات.'],
            calling_codes=['+971'],
            bordering_countries_iso3166_1_alpha_3=['OMN', 'SAU'],
            area_in_square_kilometers=83600.0,
            latitude=24.0,
            longitude=54.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Emirati',
            demonym_in_english_male='Emirati',
            alternative_spellings=['AE', 'UAE', 'Emirates'],
        ))
        
        languages_for_GB: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_GB.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'United Kingdom',
            'United Kingdom of Great Britain and Northern Ireland',
            'GB',
            'GBR',
            flag_emoji='🇬🇧',
            languages=languages_for_GB,
            currencies=[Currency('GBP', 'British pound', '£')],
            country_code_iso3166_1_numeric='826',
            country_code_ioc='GBR',
            capitals=['London'],
            region='Europe',
            subregion='Northern Europe',
            top_level_domains=['.uk'],
            calling_codes=['+44'],
            bordering_countries_iso3166_1_alpha_3=['IRL'],
            area_in_square_kilometers=242900.0,
            latitude=54.0,
            longitude=-2.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='British',
            demonym_in_english_male='British',
            alternative_spellings=['GB', 'UK', 'Great Britain'],
        ))
        
        languages_for_US: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_US.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'United States',
            'United States of America',
            'US',
            'USA',
            flag_emoji='🇺🇸',
            languages=languages_for_US,
            currencies=[Currency('USD', 'United States dollar', '$')],
            country_code_iso3166_1_numeric='840',
            country_code_ioc='USA',
            capitals=['Washington D.C.'],
            region='Americas',
            subregion='North America',
            top_level_domains=['.us'],
            calling_codes=[
                '+1201', '+1202', '+1203', '+1205', '+1206', '+1207', '+1208', '+1209', '+1210', '+1212', '+1213', '+1214', '+1215', '+1216', '+1217', '+1218', '+1219', '+1220', '+1223', '+1224',
                '+1225', '+1227', '+1228', '+1229', '+1231', '+1234', '+1239', '+1240', '+1248', '+1251', '+1252', '+1253', '+1254', '+1256', '+1260', '+1262', '+1267', '+1269', '+1270', '+1272',
                '+1274', '+1276', '+1279', '+1281', '+1283', '+1301', '+1302', '+1303', '+1304', '+1305', '+1307', '+1308', '+1309', '+1310', '+1312', '+1313', '+1314', '+1315', '+1316', '+1317',
                '+1318', '+1319', '+1320', '+1321', '+1323', '+1325', '+1326', '+1327', '+1330', '+1331', '+1332', '+1334', '+1336', '+1337', '+1339', '+1341', '+1346', '+1347', '+1351', '+1352',
                '+1360', '+1361', '+1364', '+1380', '+1385', '+1386', '+1401', '+1402', '+1404', '+1405', '+1406', '+1407', '+1408', '+1409', '+1410', '+1412', '+1413', '+1414', '+1415', '+1417',
                '+1419', '+1423', '+1424', '+1425', '+1430', '+1432', '+1434', '+1435', '+1440', '+1442', '+1443', '+1445', '+1447', '+1448', '+1458', '+1463', '+1464', '+1469', '+1470', '+1475',
                '+1478', '+1479', '+1480', '+1484', '+1500', '+1501', '+1502', '+1503', '+1504', '+1505', '+1507', '+1508', '+1509', '+1510', '+1512', '+1513', '+1515', '+1516', '+1517', '+1518',
                '+1520', '+1521', '+1522', '+1523', '+1524', '+1525', '+1526', '+1527', '+1528', '+1529', '+1530', '+1531', '+1532', '+1533', '+1534', '+1535', '+1538', '+1539', '+1540', '+1541',
                '+1542', '+1543', '+1544', '+1545', '+1546', '+1547', '+1549', '+1550', '+1551', '+1552', '+1553', '+1554', '+1556', '+1557', '+1558', '+1559', '+1561', '+1562', '+1563', '+1564',
                '+1566', '+1567', '+1569', '+1570', '+1571', '+1572', '+1573', '+1574', '+1575', '+1577', '+1578', '+1580', '+1582', '+1585', '+1586', '+1588', '+1589', '+1601', '+1602', '+1603',
                '+1605', '+1606', '+1607', '+1608', '+1609', '+1610', '+1612', '+1614', '+1615', '+1616', '+1617', '+1618', '+1619', '+1620', '+1623', '+1626', '+1628', '+1629', '+1630', '+1631',
                '+1636', '+1640', '+1641', '+1646', '+1650', '+1651', '+1656', '+1657', '+1659', '+1660', '+1661', '+1662', '+1667', '+1669', '+1678', '+1679', '+1680', '+1681', '+1682', '+1689',
                '+1700', '+1701', '+1702', '+1703', '+1704', '+1706', '+1707', '+1708', '+1710', '+1712', '+1713', '+1714', '+1715', '+1716', '+1717', '+1718', '+1719', '+1720', '+1724', '+1725',
                '+1726', '+1727', '+1730', '+1731', '+1732', '+1734', '+1737', '+1740', '+1743', '+1747', '+1754', '+1757', '+1760', '+1762', '+1763', '+1765', '+1769', '+1770', '+1771', '+1772',
                '+1773', '+1774', '+1775', '+1779', '+1781', '+1785', '+1786', '+1801', '+1802', '+1803', '+1804', '+1805', '+1806', '+1808', '+1810', '+1812', '+1813', '+1814', '+1815', '+1816',
                '+1817', '+1818', '+1820', '+1826', '+1828', '+1830', '+1831', '+1832', '+1838', '+1839', '+1840', '+1843', '+1845', '+1847', '+1848', '+1850', '+1854', '+1856', '+1857', '+1858',
                '+1859', '+1860', '+1862', '+1863', '+1864', '+1865', '+1870', '+1872', '+1878', '+1901', '+1903', '+1904', '+1906', '+1907', '+1908', '+1909', '+1910', '+1912', '+1913', '+1914',
                '+1915', '+1916', '+1917', '+1918', '+1919', '+1920', '+1925', '+1928', '+1929', '+1930', '+1931', '+1934', '+1936', '+1937', '+1938', '+1940', '+1941', '+1943', '+1945', '+1947',
                '+1948', '+1949', '+1951', '+1952', '+1954', '+1956', '+1959', '+1970', '+1971', '+1972', '+1973', '+1975', '+1978', '+1979', '+1980', '+1983', '+1984', '+1985', '+1986', '+1989',
            ],
            bordering_countries_iso3166_1_alpha_3=['CAN', 'MEX'],
            area_in_square_kilometers=9372610.0,
            latitude=38.0,
            longitude=-97.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='American',
            demonym_in_english_male='American',
            alternative_spellings=['US', 'USA', 'United States of America'],
        ))
        
        languages_for_UY: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_UY.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Uruguay',
            'Oriental Republic of Uruguay',
            'UY',
            'URY',
            flag_emoji='🇺🇾',
            languages=languages_for_UY,
            currencies=[Currency('UYU', 'Uruguayan peso', '$')],
            country_code_iso3166_1_numeric='858',
            country_code_ioc='URU',
            capitals=['Montevideo'],
            region='Americas',
            subregion='South America',
            top_level_domains=['.uy'],
            calling_codes=['+598'],
            bordering_countries_iso3166_1_alpha_3=['ARG', 'BRA'],
            area_in_square_kilometers=181034.0,
            latitude=-33.0,
            longitude=-56.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Uruguayan',
            demonym_in_english_male='Uruguayan',
            alternative_spellings=['UY', 'Oriental Republic of Uruguay', 'República Oriental del Uruguay'],
        ))
        
        languages_for_UZ: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("rus"):
            languages_for_UZ.append(language_utilities.get_language_from_code_iso639_3("rus"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("uzb"):
            languages_for_UZ.append(language_utilities.get_language_from_code_iso639_3("uzb"))
        result.append(Country(
            'Uzbekistan',
            'Republic of Uzbekistan',
            'UZ',
            'UZB',
            flag_emoji='🇺🇿',
            languages=languages_for_UZ,
            currencies=[Currency('UZS', 'Uzbekistani soʻm', "so'm")],
            country_code_iso3166_1_numeric='860',
            country_code_ioc='UZB',
            capitals=['Tashkent'],
            region='Asia',
            subregion='Central Asia',
            top_level_domains=['.uz'],
            calling_codes=['+998'],
            bordering_countries_iso3166_1_alpha_3=['AFG', 'KAZ', 'KGZ', 'TJK', 'TKM'],
            area_in_square_kilometers=447400.0,
            latitude=41.0,
            longitude=64.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Uzbekistani',
            demonym_in_english_male='Uzbekistani',
            alternative_spellings=['UZ', 'Republic of Uzbekistan', 'O‘zbekiston Respublikasi', 'Ўзбекистон Республикаси'],
        ))
        
        languages_for_VU: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("bis"):
            languages_for_VU.append(language_utilities.get_language_from_code_iso639_3("bis"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_VU.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("fra"):
            languages_for_VU.append(language_utilities.get_language_from_code_iso639_3("fra"))
        result.append(Country(
            'Vanuatu',
            'Republic of Vanuatu',
            'VU',
            'VUT',
            flag_emoji='🇻🇺',
            languages=languages_for_VU,
            currencies=[Currency('VUV', 'Vanuatu vatu', 'Vt')],
            country_code_iso3166_1_numeric='548',
            country_code_ioc='VAN',
            capitals=['Port Vila'],
            region='Oceania',
            subregion='Melanesia',
            top_level_domains=['.vu'],
            calling_codes=['+678'],
            bordering_countries_iso3166_1_alpha_3=[],
            area_in_square_kilometers=12189.0,
            latitude=-16.0,
            longitude=167.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Ni-Vanuatu',
            demonym_in_english_male='Ni-Vanuatu',
            alternative_spellings=['VU', 'Republic of Vanuatu', 'Ripablik blong Vanuatu', 'République de Vanuatu'],
        ))
        
        languages_for_VA: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ita"):
            languages_for_VA.append(language_utilities.get_language_from_code_iso639_3("ita"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("lat"):
            languages_for_VA.append(language_utilities.get_language_from_code_iso639_3("lat"))
        result.append(Country(
            'Vatican City',
            'Vatican City State',
            'VA',
            'VAT',
            flag_emoji='🇻🇦',
            languages=languages_for_VA,
            currencies=[Currency('EUR', 'Euro', '€')],
            country_code_iso3166_1_numeric='336',
            country_code_ioc='',
            capitals=['Vatican City'],
            region='Europe',
            subregion='Southern Europe',
            top_level_domains=['.va'],
            calling_codes=['+3906698', '+379'],
            bordering_countries_iso3166_1_alpha_3=['ITA'],
            area_in_square_kilometers=0.44,
            latitude=41.9,
            longitude=12.45,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Vatican',
            demonym_in_english_male='Vatican',
            alternative_spellings=['VA', 'Holy See (Vatican City State)', 'Vatican City State', 'Vatican', 'Stato della Città del Vaticano'],
        ))
        
        languages_for_VE: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("spa"):
            languages_for_VE.append(language_utilities.get_language_from_code_iso639_3("spa"))
        result.append(Country(
            'Venezuela',
            'Bolivarian Republic of Venezuela',
            'VE',
            'VEN',
            flag_emoji='🇻🇪',
            languages=languages_for_VE,
            currencies=[Currency('VES', 'Venezuelan bolívar soberano', 'Bs.S.')],
            country_code_iso3166_1_numeric='862',
            country_code_ioc='VEN',
            capitals=['Caracas'],
            region='Americas',
            subregion='South America',
            top_level_domains=['.ve'],
            calling_codes=['+58'],
            bordering_countries_iso3166_1_alpha_3=['BRA', 'COL', 'GUY'],
            area_in_square_kilometers=916445.0,
            latitude=8.0,
            longitude=-66.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Venezuelan',
            demonym_in_english_male='Venezuelan',
            alternative_spellings=['VE', 'Bolivarian Republic of Venezuela', 'Venezuela, Bolivarian Republic of', 'República Bolivariana de Venezuela'],
        ))
        
        languages_for_VN: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("vie"):
            languages_for_VN.append(language_utilities.get_language_from_code_iso639_3("vie"))
        result.append(Country(
            'Vietnam',
            'Socialist Republic of Vietnam',
            'VN',
            'VNM',
            flag_emoji='🇻🇳',
            languages=languages_for_VN,
            currencies=[Currency('VND', 'Vietnamese đồng', '₫')],
            country_code_iso3166_1_numeric='704',
            country_code_ioc='VIE',
            capitals=['Hanoi'],
            region='Asia',
            subregion='South-Eastern Asia',
            top_level_domains=['.vn'],
            calling_codes=['+84'],
            bordering_countries_iso3166_1_alpha_3=['KHM', 'CHN', 'LAO'],
            area_in_square_kilometers=331212.0,
            latitude=16.16666666,
            longitude=107.83333333,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Vietnamese',
            demonym_in_english_male='Vietnamese',
            alternative_spellings=['VN', 'Socialist Republic of Vietnam', 'Cộng hòa Xã hội chủ nghĩa Việt Nam', 'Viet Nam'],
        ))
        
        languages_for_YE: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ara"):
            languages_for_YE.append(language_utilities.get_language_from_code_iso639_3("ara"))
        result.append(Country(
            'Yemen',
            'Republic of Yemen',
            'YE',
            'YEM',
            flag_emoji='🇾🇪',
            languages=languages_for_YE,
            currencies=[Currency('YER', 'Yemeni rial', '﷼')],
            country_code_iso3166_1_numeric='887',
            country_code_ioc='YEM',
            capitals=["Sana'a"],
            region='Asia',
            subregion='Western Asia',
            top_level_domains=['.ye'],
            calling_codes=['+967'],
            bordering_countries_iso3166_1_alpha_3=['OMN', 'SAU'],
            area_in_square_kilometers=527968.0,
            latitude=15.0,
            longitude=48.0,
            is_landlocked=False,
            is_un_member=True,
            demonym_in_english_female='Yemeni',
            demonym_in_english_male='Yemeni',
            alternative_spellings=['YE', 'Yemeni Republic', 'al-Jumhūriyyah al-Yamaniyyah'],
        ))
        
        languages_for_ZM: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_ZM.append(language_utilities.get_language_from_code_iso639_3("eng"))
        result.append(Country(
            'Zambia',
            'Republic of Zambia',
            'ZM',
            'ZMB',
            flag_emoji='🇿🇲',
            languages=languages_for_ZM,
            currencies=[Currency('ZMW', 'Zambian kwacha', 'ZK')],
            country_code_iso3166_1_numeric='894',
            country_code_ioc='ZAM',
            capitals=['Lusaka'],
            region='Africa',
            subregion='Eastern Africa',
            top_level_domains=['.zm'],
            calling_codes=['+260'],
            bordering_countries_iso3166_1_alpha_3=['AGO', 'BWA', 'COD', 'MWI', 'MOZ', 'NAM', 'TZA', 'ZWE'],
            area_in_square_kilometers=752612.0,
            latitude=-15.0,
            longitude=30.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Zambian',
            demonym_in_english_male='Zambian',
            alternative_spellings=['ZM', 'Republic of Zambia'],
        ))
        
        languages_for_ZW: list[Language] = []
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("bwg"):
            languages_for_ZW.append(language_utilities.get_language_from_code_iso639_3("bwg"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("eng"):
            languages_for_ZW.append(language_utilities.get_language_from_code_iso639_3("eng"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("kck"):
            languages_for_ZW.append(language_utilities.get_language_from_code_iso639_3("kck"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("khi"):
            languages_for_ZW.append(language_utilities.get_language_from_code_iso639_3("khi"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ndc"):
            languages_for_ZW.append(language_utilities.get_language_from_code_iso639_3("ndc"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("nde"):
            languages_for_ZW.append(language_utilities.get_language_from_code_iso639_3("nde"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("nya"):
            languages_for_ZW.append(language_utilities.get_language_from_code_iso639_3("nya"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("sna"):
            languages_for_ZW.append(language_utilities.get_language_from_code_iso639_3("sna"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("sot"):
            languages_for_ZW.append(language_utilities.get_language_from_code_iso639_3("sot"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("toi"):
            languages_for_ZW.append(language_utilities.get_language_from_code_iso639_3("toi"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tsn"):
            languages_for_ZW.append(language_utilities.get_language_from_code_iso639_3("tsn"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("tso"):
            languages_for_ZW.append(language_utilities.get_language_from_code_iso639_3("tso"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("ven"):
            languages_for_ZW.append(language_utilities.get_language_from_code_iso639_3("ven"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("xho"):
            languages_for_ZW.append(language_utilities.get_language_from_code_iso639_3("xho"))
        if LanguageCodeConversionUtilities().iso639_3_code_is_supported("zib"):
            languages_for_ZW.append(language_utilities.get_language_from_code_iso639_3("zib"))
        result.append(Country(
            'Zimbabwe',
            'Republic of Zimbabwe',
            'ZW',
            'ZWE',
            flag_emoji='🇿🇼',
            languages=languages_for_ZW,
            currencies=[Currency('BWP', 'Botswana pula', 'P'), Currency('CNY', 'Chinese yuan', '¥'), Currency('EUR', 'Euro', '€'), Currency('GBP', 'British pound', '£'), Currency('INR', 'Indian rupee', '₹'), Currency('JPY', 'Japanese yen', '¥'), Currency('USD', 'United States dollar', '$'), Currency('ZAR', 'South African rand', 'Rs'), Currency('ZWB', 'Zimbabwean bonds', '$')],
            country_code_iso3166_1_numeric='716',
            country_code_ioc='ZIM',
            capitals=['Harare'],
            region='Africa',
            subregion='Eastern Africa',
            top_level_domains=['.zw'],
            calling_codes=['+263'],
            bordering_countries_iso3166_1_alpha_3=['BWA', 'MOZ', 'ZAF', 'ZMB'],
            area_in_square_kilometers=390757.0,
            latitude=-20.0,
            longitude=30.0,
            is_landlocked=True,
            is_un_member=True,
            demonym_in_english_female='Zimbabwean',
            demonym_in_english_male='Zimbabwean',
            alternative_spellings=['ZW', 'Republic of Zimbabwe'],
        ))
        

        return result
