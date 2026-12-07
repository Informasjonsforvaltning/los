# Los publiseringspakke

Denne pakken inneholder Los 4.0 – arbeidsutgave 2 som SKOS-vokabular, med Excel-master og valideringsresultater. Utgaven omfatter hele Los. Denne runden med faglig kvalitetssikring gjelder særlig vegtrafikk, kjøretøy og turvogntransport.

## Versjon

Metadata i vokabularet angir:

- `dct:hasVersion`: `4.0.0-rc.1.2`
- `owl:versionInfo`: `Los 4.0 – arbeidsutgave 2`
- `dct:issued`: `2026-12-07`

Høringspakken for RC1 ble satt sammen 6. august 2026 og oppdatert 24. august 2026. Oppdateringen omfattet revidert struktur for drikkevanns-, spillvanns- og overvannsinfrastruktur, utvidet medlemskap i samlingen «Kommune» og en samlet kvalitetssikring av etiketter og inklusjonsmerknader på bokmål, nynorsk og engelsk.

## Innlasting og kvalitetssikring i Skosmos

Etter fletting og bestått validering på `master` merkes pakken med taggen `v4.0.0-rc.1.2`. Bruk `data/los.ttl` fra denne taggen ved manuell innlasting.

Kontroller følgende i Skosmos etter innlasting.

- Kontroller at «Versjon» viser **Los 4.0 – arbeidsutgave 2**, og at søk på «YSK» finner «Yrkessjåførkompetanse» under «Vegtrafikk».
- Åpne «Trafikkontroll». De to direkte undertemaene skal være «Trafikkontroll langs veg» og «Kontroll av transportforetak».
- Følg «Se også» fra «Førerkort» til «Førerett» og tilbake. «Turvogntransport» skal ligge direkte under «Trafikk og transport».

Oppdater [arbeidssiden](docs/index.md) når innlastingen er bekreftet. Ved faglig gjennomgang ønsker vi særlig eksempler på uttrekk av [bestemte kjøretøytyper i Transportportalen (#554)](https://github.com/Informasjonsforvaltning/los/issues/554) og på [kompetansebevis utover yrkessjåførkompetanse (#563)](https://github.com/Informasjonsforvaltning/los/issues/563). Oppgi utgave `4.0.0-rc.1.2` og Los-tema ved tilbakemelding.

## Innhold

- `data/los.ttl`: autoritativ Turtle-fil for publisering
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

- 684 `skos:Concept`
- 10 `skos:Collection`
- 15 toppbegreper
- 669 `skos:broader`
- 669 inverse `skos:narrower`
- 10 «Se også»-koblinger, publisert som 20 `skos:related`-tripler
- 7 543 RDF-tripler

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
- Skosify fullførte med 7 543 tripler inn og ut. Resultatet er isomorft med publiseringsfilen.

Skosify-loggen inneholder informative meldinger om at verktøyet ikke transformerer enkelte XKOS- og EUVoc-egenskaper. Egenskapene er beholdt.

## Bruk

Autoritativ publiseringsfil er `data/los.ttl`. `validation/los-skosified.ttl` er et valideringsartefakt og skal ikke erstatte den autoritative filen uten en eksplisitt beslutning.

Hele byggingen og valideringen kjøres slik:

```bash
python3 scripts/generate_turtle.py
python3 scripts/finalize_turtle.py
python3 scripts/validate_release.py
```

Faglige endringer gjøres i `source/los-source.xlsx`. Deretter regenereres `data/los.ttl`, statisk RDF flettes inn og hele pakken valideres. Pull requests skal inneholde både kildeendringen og de regenererte artefaktene.

Registrer en «Se også»-kobling én gang i kolonnen `skos:related` i Excel. Bruk temaets referanse, for eksempel `los:150004` for «Vegnett». Flere referanser i én celle kan skilles med semikolon. Generatoren legger inn begge retningene. Valideringen kontrollerer at koblingen går mellom to ulike Los-temaer på hver sin gren i hierarkiet.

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
