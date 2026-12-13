# CountryInformation

CountryInformation is a project to provide certain country- and language-information in a way which is well processable programmatically.
CountryInformation fully relies on [countries](https://github.com/mledoze/countries) and therefore also uses the same license.
Many thanks to [mledoze](https://github.com/mledoze) for this great project and also many thanks to all contributors of [countries](https://github.com/mledoze/countries) who make it possible to use the data in a very easy way.

This project provides the country- and language-information in a Python-package to be available and usable in your Python-scripts.
This project is optimized to provide the country- and language-information in the [RFC-5646](https://datatracker.ietf.org/doc/html/rfc5646)-/[BCP-47](https://developer.mozilla.org/en-US/docs/Glossary/BCP_47_language_tag)-format.

## Usage

See the [readme of the codeunit](./CountryInformation/ReadMe.md) for installation and usage of the Python-package.

The data which are provided by the library are also available as CSV-files in [CountryInformation/Other/Resources/Data](./CountryInformation/Other/Resources/Data).
Their structure is described in [Generated data files](./CountryInformation/Other/Reference/ReferenceContent/Articles/GeneratedDataFiles.md).

## Development

This repository uses the common project structure of [ScriptCollection](https://github.com/anionDev/ScriptCollection).
The required tools are listed in [Hints](./CountryInformation/Other/Reference/ReferenceContent/Hints.md).

- Build all codeunits (including tests and linting): `scbuildcodeunits` (or `task bb`)
- Run the linting only: `sclinting`
- Run the tests only: `pytest CountryInformation/CountryInformationTests`

The data are taken from the git-submodule [countries](https://github.com/mledoze/countries) in `Other/Resources/Submodules/countries` during the build.

## Contributing

See [Contributing.md](./Contributing.md).

## License

See [License.txt](./License.txt).
