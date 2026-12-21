# Los publiseringspakke

**Los 4.0 – arbeidsutgave 5** omfatter hele vokabularet. «Privatøkonomi» er nytt hovedtema. Utgaven skiller blant annet mellom ulike former for fullmakt, mellom ytelser og tjenester og mellom gebyrer og tjenestene de gjelder. [Endringsloggen](documentation/CHANGELOG.md) viser hva som er endret og hvilke tidligere merkinger som må vurderes på nytt.

## Versjon

| Egenskap | Verdi |
| --- | --- |
| `dct:hasVersion` | `4.0.0-rc.1.5` |
| `owl:versionInfo` | Los 4.0 – arbeidsutgave 5 |
| `dct:issued` | `2026-12-21` |

Høringspakken for RC1 ble satt sammen 6. august 2026 og oppdatert 24. august 2026. Oppdateringen omfattet revidert struktur for drikkevanns-, spillvanns- og overvannsinfrastruktur, utvidet medlemskap i samlingen «Kommune» og en samlet kvalitetssikring av etiketter og inklusjonsmerknader på bokmål, nynorsk og engelsk.

## Innlasting og kvalitetssikring i Skosmos

Etter fletting og bestått validering på `master` merkes den flettede versjonen med taggen `v4.0.0-rc.1.5`. Bruk `data/los.ttl` fra denne taggen til manuell innlasting i Skosmos.

Kontroller først at «Versjon» viser **Los 4.0 – arbeidsutgave 5**. «Privatøkonomi» skal være ett av 18 hovedtemaer og ha åtte direkte undertemaer. Prøv deretter disse oppslagene.

| Kontroll | Forventet resultat |
| --- | --- |
| Søk på «Legalfullmakt» | «Legalfullmakt for nærstående» vises som ett av fire undertemaer under «Fullmakt og vergemål». [#741](https://github.com/Informasjonsforvaltning/los/issues/741) |
| Søk på «pleiepenger» på bokmål og «pleiepengar» på nynorsk | Det skal være mulig å skille pleiepenger i livets sluttfase fra pleiepenger for sykt barn eller voksen med utviklingshemming. [#784](https://github.com/Informasjonsforvaltning/los/issues/784) |
| Søk på «Pasientsikkerhet» og «Pasienttryggleik» på hver sin målform | Begge gir «Pasient- og brukersikkerhet» med ID `040100`. Følg «Se også» til «Pasientskade» og tilbake. [#777](https://github.com/Informasjonsforvaltning/los/issues/777) |
| Åpne «Arv og skifte» | Seks direkte undertemaer, blant dem «Skifteattest» og «Uskifteattest». [#778](https://github.com/Informasjonsforvaltning/los/issues/778) |
| Søk på «Avfallsgebyr» | «Renovasjonsgebyr» vises. Kontroller i både Skosmos og API-et at «Renovasjonsgebyr» og «Feie- og tilsynsgebyr» er direkte medlemmer av «Kommune». [#779](https://github.com/Informasjonsforvaltning/los/issues/779) |

Oppdater [arbeidssiden](docs/index.md) når innlastingen er bekreftet. Oppgi utgave `4.0.0-rc.1.5`, Los-tema, språk og faktisk resultat ved tilbakemeldinger.

## Innhold

- `data/los.ttl` er Turtle-filen for publisering.
- [`data/los-data-theme.csv`](data/los-data-theme.csv) gir forslag til EU-datatemaer for datasett merket med Los.
- `source/los-source.xlsx`: Excel-kilden som Turtle-filen er basert på
- `source/xkos-property-labels.ttl`: obligatoriske etiketter og beskrivelser for XKOS-egenskaper i brukergrensesnittet
- `scripts/generate_turtle.py`: genererer Los-grafen fra Excel-kilden
- `scripts/finalize_turtle.py`: fletter obligatorisk statisk RDF inn i en regenerert Turtle-fil
- `scripts/validate_release.py`: validerer publiseringsfilen og oppdaterer valideringsartefaktene
- `validation/los-shapes.ttl`: komplette SHACL-regler for Los
- `validation/los-shapes-core.ttl`: kjerneutgave av SHACL-reglene
- `validation/shacl-report.txt`: resultat fra SHACL-kontrollen
- `validation/skosify.log`: meldinger fra Skosify
- `validation/los-skosified.ttl`: Turtle skrevet ut av Skosify
- `validation/custom-quality-report.txt`: supplerende kvalitetskontroller
- `docs/`: redigerbare Markdown-mastere og inngang til dokumentasjonen
- `mkdocs.yml`: oppsett for HTML-utgaven av arbeidssiden og dokumentasjonen
- `requirements-docs.txt`: låst versjon av verktøyet som bygger HTML
- `documentation/CHANGELOG.md`: endringslogg for pakken
- `documentation/VALIDATION.md`: valideringsmetode og resultater
- `documentation/LICENSE.txt`: lisensinformasjon
- `documentation/source/`: Word-kilder fra RC1 og det uendrede høringsnotatet
- `SHA256SUMS.txt`: kontrollsummer for alle filer i pakken

## Gjeldende dokumentgrunnlag

Følgende dokumenter er redigerbare mastere og gjeldende arbeidsgrunnlag:

- [`docs/formal-og-bruksomrader.md`](docs/formal-og-bruksomrader.md)
- [`docs/design-og-modelleringsprinsipper.md`](docs/design-og-modelleringsprinsipper.md)

De er merket «Redaktørens utkast» og kan endres etter behandling av høringssvar. Word-utgavene i `documentation/source/` beholdes som kildekopier fra RC1, men skal ikke redigeres parallelt med Markdown-filene.

Høringsnotatet beholdes uendret og kun som Word-fil: [`documentation/source/horingsnotat-los-4-0.docx`](documentation/source/horingsnotat-los-4-0.docx). En samlet inngang til dokumentasjonen finnes i [`docs/`](docs/index.md).

Historiske dokumentutkast er ikke lagt inn i arbeidsgrenen for Los 4.

## HTML-publisering

Den midlertidige arbeidssiden og dokumentasjonen bygges fra Markdown-filene med MkDocs. Den ferdige HTML-utgaven publiseres i mappen `los4/` på `gh-pages`. Dette gir en egen arbeidsside under `/los/los4/` uten å endre roten eller de eksisterende Los 3-sidene.

Bygg lokalt slik:

```bash
python3 -m pip install --requirement requirements-docs.txt
python3 -m mkdocs build --strict
```

Byggeresultatet legges i `site/` og skal ikke redigeres eller sjekkes inn manuelt. Arbeidsflyten `.github/workflows/publish-docs.yml` bygger dokumentasjonen i pull requests. Etter sammenslåing til `master` erstatter den bare mappen `los4/` på `gh-pages` og lar avviklingssiden og alt Los 3-innhold stå urørt.

## Nøkkeltall

| Innhold | Antall |
| --- | ---: |
| Temaer (`skos:Concept`) | 812 |
| Hovedtemaer | 18 |
| Samlinger (`skos:Collection`) | 10 |
| Koblinger til overordnet tema (`skos:broader`) | 794 |
| Koblinger til underordnet tema (`skos:narrower`) | 794 |
| Gjensidige «Se også»-koblinger | 78 |
| `skos:related`-tripler | 156 |
| Direkte koblinger til EUs datatemaer (`skos:broadMatch`) | 61 |
| Los-temaer med forslag i oppslagstabellen | 268 |
| RDF-tripler i alt | 9 308 |

`xkos:belongsTo` er ikke tatt med i denne utgaven.

## Valideringsstatus

- RDF/Turtle-parsing: bestått
- SHACL: `Conforms: True`
- Hierarkiske sykler: ingen funnet
- Manglende inverse `skos:narrower`: ingen
- Manglende bokmåls- eller nynorsketiketter på begreper: ingen
- Obligatoriske etiketter og beskrivelser for `xkos:inclusionNote` og `xkos:exclusionNote`: til stede
- Begrepsidentiteten for de reviderte begrepene under «Arbeid» er samordnet på bokmål, nynorsk og engelsk
- Samsvar med Excel-kilden og statisk RDF: identisk graf
- `skos:prefLabel`/`skos:altLabel`-kollisjoner: ingen
- Inklusjons- og eksklusjonsmerknader uten parallelltekst på bokmål og nynorsk: ingen
- Skosify fullførte med 9 308 tripler inn og ut. Resultatet er isomorft med publiseringsfilen.

Skosify-loggen inneholder informative meldinger om at verktøyet ikke transformerer enkelte XKOS- og EUVoc-egenskaper. Egenskapene er beholdt.

## Bruk

Autoritativ publiseringsfil er `data/los.ttl`. `validation/los-skosified.ttl` er et valideringsartefakt og skal ikke erstatte den autoritative filen uten en eksplisitt beslutning.

Hele byggingen og valideringen kjøres slik:

```bash
python3 scripts/generate_turtle.py
python3 scripts/finalize_turtle.py
python3 scripts/validate_release.py
python3 -m unittest discover -s tests
```

Faglige endringer gjøres i `source/los-source.xlsx`. Deretter regenereres `data/los.ttl`, statisk RDF flettes inn og hele pakken valideres. Pull requests skal inneholde både kildeendringen og de regenererte artefaktene.

Registrer en «Se også»-kobling én gang i kolonnen `skos:related` i Excel. Bruk temaets referanse, for eksempel `los:150004` for «Vegnett». Flere referanser i én celle kan skilles med semikolon. Generatoren legger inn begge retningene. Valideringen kontrollerer at koblingen går mellom to ulike Los-temaer på hver sin gren i hierarkiet.

Før en kobling til et bredere tema i et eksternt vokabular i kolonnen `skos:broadMatch`. Bruk måltemaets fulle URI. For «Sjøkart» er verdien `http://publications.europa.eu/resource/authority/data-theme/TRAN`. Plasseringen i Los angis fortsatt i `skos:broader`.

### Oppslag i EUs datatemaer

[Oppslagstabellen](data/los-data-theme.csv) genereres fra Excel sammen med Turtle. Slå opp temaets lokale ID i `los_id` (tekst med innledende nuller). `data_theme_uri` er et forslag til datasettets `dcat:theme`. `kilde_los_id` viser hvilket Los-tema som har den direkte koblingen i Turtle. Mangler en ID i tabellen, har utgaven ingen forslag for den.

Bruk Excel-kolonnen «Foreslå datatema for undertemaer» på raden som har den direkte EU-koblingen.

| Verdi i cellen | Hvem får forslaget fra denne raden? |
| --- | --- |
| Tom celle | Bare temaet selv |
| `ja` | Temaet og alle temaer under det i hierarkiet |
| Én eller flere referanser skilt med semikolon | Temaet og bare de oppførte direkte undertemaene |

På raden for «Identitet og folkeregistrering» står `los:050046`. Dermed får «Postadresse i Folkeregisteret» forslaget `GOVE` fra denne raden. Generatoren kontrollerer at hver oppført referanse peker på et direkte undertema.

En egen kobling har forrang. Ellers brukes nærmeste overordnede tema med en regel som gjelder for oppslaget langs `skos:broader`. «Se også» og samlingsmedlemskap gir ingen forslag. Bare de direkte koblingene publiseres som `skos:broadMatch` i Turtle.

Eksempel: Oppslag på «Dagaktivitetstilbud» gir `HEAL` via «Omsorg». For et datasett om kommunens tid fra søknad til vedtak kan utgiveren velge `GOVE` alene. Et datasett som måler tiden fra vedtak til mottatt omsorgstjeneste, passer under `HEAL`. Tilsvarende kan utgiveren velge `GOVE` alene for saksbehandlingstid ved skatteoppgjør eller utstedelse av prøvingsattester. Tabellen endrer ingen datasettbeskrivelser.

## Arbeidsflyt i GitHub

1. Opprett eller bruk et issue som beskriver behovet og ønsket resultat.
2. Gjør endringen i en egen gren.
3. Kjør generering og validering lokalt.
4. Opprett en pull request til `master` og knytt den til issuet.
5. Slå sammen etter faglig kontroll og bestått automatisk validering.

Grenen `gh-pages` inneholder avviklingssiden og det historiske innholdet for Los 3. Disse filene forvaltes separat. Bare den avgrensede mappen `los4/` oppdateres automatisk fra `master` av dokumentasjonsjobben.

Sluttføringen kontrollerer først at genererte `skos:altLabel` samsvarer én-til-én med Excel-kilden. Flere alternative termer i samme celle skal være skilt med semikolon, mens komma bevares som en del av termen. Ved avvik stoppes steget før Turtle-filen overskrives. Deretter flettes `source/xkos-property-labels.ttl` inn. Valideringen kontrollerer blant annet RDF-syntaks, reglene i SHACL-formene, nøyaktig samsvar med kildegrunnlaget, hierarkiet, språkparallellitet, etikettkollisjoner og Skosify-isomorfi.

## Lisens

Vokabularet angir Creative Commons Navngivelse 4.0 internasjonal, CC BY 4.0, i `dct:license`.
