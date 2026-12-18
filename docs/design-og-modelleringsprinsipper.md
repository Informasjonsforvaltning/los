# Los 4 – design- og modelleringsprinsipper

> **Redaktørens utkast**<br>
> Revidert etter høringen av Los 4.0 RC1. Eksemplene bygger på [arbeidsutgave 4](https://github.com/Informasjonsforvaltning/los/tree/v4.0.0-rc.1.4) der annet ikke er oppgitt.

Prinsippene hjelper redaksjonen å velge, plassere, navngi og avgrense temaer i Los. De viser også hva virksomhetene kan legge til grunn når de bruker Los i egne løsninger. Se [Formål, verdi og bruksområder for Los 4](formal-og-bruksomrader.md) for en innføring.

## 1. Formål og arkitektur

Los er et felles tematisk vokabular for offentlig sektor. Virksomhetenes behov for å klassifisere og finne igjen tjenester, datasett, informasjon og andre ressurser på tvers av organisasjoner og systemer er førende for valg av temaer, plassering og navn. Innbyggerne skal også kunne finne fram med ord de kjenner.

- Et **tema** er et avgrenset emne vi bruker til å klassifisere ressurser. Hvert Los-tema representeres som `skos:Concept`.
- Et tema kan favne flere **fagbegreper**. «Barnehageplass» omfatter blant annet opptak, venteliste og foreldrebetaling. En begrepskatalog kan definere hvert av disse begrepene.
- En **betegnelse** er et språklig uttrykk for et tema eller begrep. Et tema kan ha et foretrukket navn og flere alternative betegnelser på hvert språk.

Temahierarkiet skal være stabilt selv om virksomheter omorganiserer arbeidet. Sektorene kan beholde sin faglige detaljering og knytte egne vokabularer til Los. Felles merking gir grunnlag for oversikt og sammenstilling. Ved telling må man ta høyde for at samme ressurs kan være merket med flere temaer.

## 2. Entydig plassering i hierarkiet

**Hvert tema har én plass i hierarkiet. En ressurs kan handle om flere temaer.**

Et hovedtema har ingen overordnede Los-temaer. Alle andre temaer har nøyaktig ett direkte overordnet tema. Dermed kan brukeren både se hvilke undertemaer som inngår i et fagområde, og følge én entydig vei fra et detaljert tema til hovedtemaet.

Plasser temaet der det faglig hører hjemme. Ved behov for andre innganger kan redaksjonen bruke alternative betegnelser, «Se også» eller samlinger.

Hvis plasseringen gir et misvisende bilde av temaet, skal redaksjonen vurdere en annen plassering. Før et publisert tema flyttes, skal redaksjonen vurdere konsekvensene for eksisterende merking, uttrekk, navigasjon og eksterne koblinger. Følg prinsipp 17 om versjonering og varsling.

**Fra og med Los 4.0 skal hvert eksisterende tema beholde alle sine tidligere overordnede temaer innenfor samme hovedversjon.** Det gjelder både direkte og indirekte overordnede temaer. Et nytt mellomnivå kan gjøre en tidligere direkte forelder indirekte overordnet. Hvis temaet mister ett eller flere overordnede temaer, kreves en ny hovedversjon.

## 3. Hierarkiske relasjoner

`skos:broader` peker fra et tema til det direkte overordnede temaet. `skos:narrower` viser forbindelsen motsatt vei. Relasjonen viser hvor temaet hører hjemme i den tematiske klassifikasjonen.

Los skiller i hovedmodellen ikke mellom ulike typer hierarkiske relasjoner, for eksempel mellom «er en type» og «er en del av». En mer spesifikk relasjon som `xkos:isPartOf` eller `xkos:hasPart` krever et dokumentert behov for å behandle forskjellen maskinelt.

**Kontrollspørsmål ved plassering**

> Hvis en katalog viser ressursene under et tema og alle undertemaene samlet, vil brukeren forstå hvorfor ressurser merket med det nye undertemaet er med?

En rapport om universell utforming av apper hører naturlig med i et bredt uttrekk om «Digital inkludering». At «Digital inkludering» har en «Se også»-henvisning til «Sosial inkludering og deltakelse», gir i seg selv ingen grunn til å ta rapporten med i et uttrekk om det siste temaet.

## 4. Bruk hierarkiet aktivt

Undersøk om eksisterende temaer dekker behovet før du foreslår et nytt tema eller mellomnivå. Et nytt nivå skal representere et stabilt, gjenkjennelig fagområde og gjøre det lettere å plassere eller finne ressurser.

Vurder både dybden i hierarkiet og hvor mange valg brukeren møter på hvert nivå.

- Når et tema bare har ett undertema, bør redaksjonen finne eksempler på ressurser som trenger hvert sitt nivå. Tiltak for å gi innbyggere tilgang til teknologi kan merkes med «Digital inkludering». En rapport om tilgjengeligheten til en app kan merkes mer presist med «Universell utforming av IKT».
- Når et tema har mange undertemaer, bør redaksjonen prøve om brukerne finner fram til riktig gren. Undersøk hvilke valg de forveksler, og om tydeligere navn eller merknader kan hjelpe.

Antallet undertemaer kan gi grunn til å undersøke en gren. Det er brukernes behov som avgjør om strukturen bør endres.

<a id="5-modeller-tema-ikke-organisering"></a>

## 5. Tematisk avgrensning

Los beskriver hva en tjeneste, et datasett eller en annen ressurs handler om.

Den tematiske klassifiseringen skal så langt som mulig være uavhengig av

- hvem som har ansvaret for ressursen
- hvilke handlinger brukeren kan utføre
- hvilken type ressurs som tilbys
- hvilken konkret tjeneste, løsning eller plattform som benyttes
- hvilke rettigheter eller tilganger brukeren har.

Disse egenskapene kan beskrives gjennom andre metadata, vokabularer, standarder eller i den aktuelle løsningen. Flere ressurser kan dermed ha samme tema selv om de har ulike funksjoner og leveres på ulike måter.

**Barnehageplass.** En søknadstjeneste, skjemaet, en veiledning om opptak, en tjeneste for å si opp plassen, et datasett over ventelister og et API som formidler søknader, kan alle merkes med «Barnehageplass». Kommunen kan bytte portal og beholde merkingen.

**Digital postkasse.** I [forslaget til neste arbeidsutgave](https://github.com/Informasjonsforvaltning/los/issues/743) får en veiledning om å opprette postkasse i Digipost temaet «Digital postkasse». Digipost og e-Boks er navn på konkrete løsninger og skal derfor holdes utenfor de alternative betegnelsene for temaet. Et vedtak om barnehageplass har fortsatt «Barnehageplass» som tema når det sendes via Digipost.

### Tema og fullmakter

Klassifisering med Los gir i seg selv ingen rettigheter og angir ikke hvilke handlinger en fullmakt omfatter.

**Ett tema kan omfatte flere handlinger.** Å inngå, endre og avslutte en leieavtale gjelder «Leie av bolig». Fullmaktsløsningen må vise hvilke av handlingene en representant kan utføre.

**Én fullmakt kan gjelde flere temaer.** [Skatteetatens eksempel på tilgang til skatteforhold](https://www.skatteetaten.no/person/skatt/delegere/tilgang/) illustrerer dette.

| Hva ønsker innbyggeren hjelp til? | Los-tema |
| --- | --- |
| Se skatteoppgjøret | Skatteoppgjør |
| Endre skattekortet | Skattekort og frikort |
| Endre og levere skattemeldingen | Skattemelding for formues- og inntektsskatt |

En innbygger som bare ønsker hjelp til å lese skatteoppgjøret, må kunne se hva tilgangen omfatter før den gis. Om tilgangen kan begrenses til å lese, må avklares med tjenesteeieren.

<a id="6-granularitet"></a>

## 6. Detaljeringsnivå

Et eget Los-tema er begrunnet når flere virksomheter har et konkret, felles behov, temaet er stabilt over tid og dagens klassifisering blir for grov. Behovet kan være felles innenfor én sektor.

Bruk de samme spørsmålene for nye og eksisterende temaer.

1. Hvem deler behovet, og hvilke ressurser må de kunne merke, finne, filtrere eller sammenstille særskilt?
2. Hvorfor vil dette være et stabilt tema over tid?
3. Hvor langt rekker dagens temaer, flere temaer på samme ressurs, merknader, alternative betegnelser, søk, samlinger eller et tilknyttet sektorvokabular?

Et eksempel under «Omfatter» kan hjelpe brukeren å finne et bredere tema. Et eget tema gjør det mulig å merke og hente ut ressursene særskilt. Behov som bare gjelder én virksomhet, kan ofte løses lokalt.

Ulike handlinger innenfor samme tema gir normalt ikke grunnlag for egne Los-temaer. Å søke, endre, klage eller avslutte kan for eksempel beskrives i tjenesten. Når det hjelper brukeren å forstå temaets avgrensning, kan handlingene også nevnes i «Omfatter».

En aktivitet kan være et selvstendig tema når den utgjør et stabilt fagområde og det finnes et felles behov for å klassifisere og finne ressurser om den særskilt. «Evakuering» er et eksempel.

> Vil temaet fortsatt være relevant dersom tjenesten endrer navn, søknadsskjemaet erstattes, arbeidsprosessen endres eller virksomheten bytter teknisk løsning?

### Tilskudd og andre offentlige virkemidler

Ordningens formål styrer klassifiseringen. Et øremerket tilskudd til et kor for å arrangere en konsert hører under «Tilskudd til kultur». Generell driftsstøtte til samme kor hører under «Tilskudd til frivillige og ideelle organisasjoner». En katalog kan bruke egne metadata for å finne støtteordninger på tvers av fagområder. En stabil gruppe ordninger kan få et eget tema når kriteriene ovenfor er oppfylt.

<a id="7-begrepsnavn"></a>

## 7. Temanavn

Hvert tema skal ha én foretrukket betegnelse (`skos:prefLabel`) på bokmål, nynorsk og engelsk. Betegnelsen skal være unik i Los på det aktuelle språket. Velg faglig presise og gjenkjennelige navn. Foretrekk etablert språkbruk når den gir tilstrekkelig presisjon.

> Vil en bruker som møter temanavnet i en treffliste, en datasettbeskrivelse eller et API-svar uten tilgang til hierarkiet, kunne forstå hvilket fagområde temaet gjelder?

«Flyttbar innretning til havs» gir leseren den maritime sammenhengen også utenfor hierarkiet. Den kortere fagbetegnelsen «Flyttbar innretning» er en alternativ betegnelse.

På hvert språk skal brukerne så langt som mulig kunne skille nærliggende temaer fra hverandre når navnene står alene. Vurder særlig navn der forskjellen bare ligger i bøyningen. Kontroller også at betegnelsene på de ulike språkene dekker samme tema.

### Grammatisk form

Los-temaer skal som hovedregel betegnes med substantiv eller substantivfraser i ubestemt form entall på bokmål og nynorsk.

Flertall brukes når dette følger av etablert språkbruk, når entallsformen gir en annen betydning, eller når flertallsformen gir en vesentlig mer naturlig og presis betegnelse på temaet. «Dagpenger» og «Foreldrepenger» er etablerte flertallsformer.

Sammenlignbare temaer skal så langt som mulig følge samme praksis. Plasseringen i hierarkiet skal ikke alene avgjøre valget mellom entall og flertall.

Betegnelser på andre språk følger etablerte språklige og faglige konvensjoner for det enkelte språket.

## 8. Faglig forankring

Bruk etablert terminologi, fagstandarder, relevant regelverk og eksisterende klassifikasjoner som kilder. Involver berørte fagmiljøer ved større revisjoner. Be dem vise hvilke ressurser de trenger å finne samlet og hvilke de trenger å skille fra hverandre.

Vurder om sektorens inndeling fungerer på tvers av virksomheter, og om den er forenlig med de øvrige prinsippene. Et skille som er viktig i én fagstandard, kan høre hjemme i sektorens eget vokabular.

## 9. Los som tematisk overbygning

Virksomheter og sektorer kan beholde egne vokabularer og klassifikasjoner og knytte dem til Los. Etabler en kobling når det er faglig samsvar. Velg en relasjon som uttrykker både retningen og graden av samsvar. Dokumenter begrunnelsen og hvem som skal vedlikeholde koblingen.

Los skal ikke utvides bare for å gjenskape en annen klassifikasjon. Når redaksjonen vurderer et hovedtema eller et tema på nivå 2, skal den også undersøke om en faglig begrunnet presisering av navn eller «Omfatter» kan gjøre koblingen til EUs datatemaer mer presis. Los’ formål og brukernes klassifiseringsbehov avgjør avgrensningen. Når ingen kategori passer, dokumenterer redaksjonen hvorfor temaet står uten fast kobling.

### EUs datatemaer

Digdir forvalter koblingene fra Los til [EUs datatemaer](https://publications.europa.eu/resource/dataset/data-theme). Skill mellom tre vurderinger.

1. **Direkte kobling.** Et mer presist Los-tema kan peke til et bredere EU-tema med `skos:broadMatch`. «Barnevern» peker til «Befolkning og samfunn» (`SOCI`).
2. **Forslag ved oppslag.** Ved hver utgivelse genereres en [oppslagstabell](https://github.com/Informasjonsforvaltning/los/blob/v4.0.0-rc.1.4/data/los-data-theme.csv). For utvalgte grener har redaksjonen bestemt at en kobling også skal gi forslag for undertemaene. «Barnevernsinstitusjon» får `SOCI` via «Barnevern». Tabellen følger `skos:broader` og viser hvilket tema forslaget kommer fra. Samlinger og «Se også» inngår ikke i beregningen.
3. **Merking av datasettet (`dcat:theme`).** Ved beskrivelse av datasett etter [DCAT-AP-NO](https://data.norge.no/specification/dcat-ap-no) skal utgiveren oppgi minst ett tema fra EUs datatemaer og bør i tillegg oppgi et Los-tema. Utgiveren vurderer om forslaget fra oppslagstabellen passer for det aktuelle datasettet. Koblingen i Los endrer ikke datasettbeskrivelsen automatisk.

SKOS gir ingen automatisk arv av koblinger. I arbeidsutgave 4 har «Digital inkludering» en kobling til `SOCI`, mens «Universell utforming av IKT» står uten forslag. Når ingen fast kobling passer, vurderer utgiveren datatema for det enkelte datasettet.

Prøv koblingene på beskrivelser av både åpne og beskyttede datasett. Emnet avgjør hvilket datatema som passer. Tilgangsnivået beskrives separat i `dct:accessRights`.

## 10. Krysstematiske vurderinger

Skill mellom en varig sammenheng i vokabularet og en sammenheng som bare gjelder én ressurs.

- **«Se også».** Bruk `skos:related` når sammenhengen er faglig begrunnet og varig, og det er nyttig å finne det ene temaet fra det andre. «Brann- og eksplosjonsvern» og «Redning og akutt beredskap» er et slikt par. Registrer forbindelsen én gang og publiser den begge veier. Den skal verken gå til temaet selv eller til et direkte eller indirekte over- eller undertema.
- **Flere temaer på én ressurs.** En veileder om brannvesenets rolle i en redningsaksjon kan merkes med begge temaene når begge står sentralt. At to temaer er relevante for én ressurs, er i seg selv utilstrekkelig grunnlag for en fast «Se også»-henvisning.

Velg det mest presise temaet som dekker innholdet. En samlet oversikt over barnehager kan merkes med «Barnehage». For et datasett om ventelister passer «Barnehageplass» bedre. Hvis katalogen vil vise datasettet også ved søk på «Barnehage», kan den inkludere undertemaene i søket. Utgiveren trenger da bare å merke datasettet med «Barnehageplass».

<a id="11-alternative-termer"></a>

## 11. Alternative betegnelser

En alternativ betegnelse (`skos:altLabel`) skal kunne brukes som navn på det samme temaet. Det kan være et synonym, et dagligdags uttrykk, en annen skrivemåte, en tidligere betegnelse eller en fagterm. Vurder om navnet fortsatt dekker temaet når innholdet endres.

Et **søkeord** er et ord noen bruker for å finne fram. Det kan gi treff i et temanavn, en alternativ betegnelse eller en merknad, avhengig av søkeløsningen. Søkenytte alene er utilstrekkelig grunnlag for å legge inn en alternativ betegnelse.

«Digital tilgjengelighet» er en alternativ betegnelse for «Universell utforming av IKT». «Nettsteder» er ett av flere eksempler under «Omfatter».

Ordinære bøyningsformer av en foretrukket betegnelse registreres normalt ikke som alternative betegnelser. Unntak kan gjøres ved dokumenterte behov for gjenfinning.

## 12. Inklusjonsmerknader

Bruk **«Omfatter»** (`xkos:inclusionNote`) når eksempler eller presiseringer gjør det lettere å velge tema. Utelat merknaden hvis den bare gjentar det som går fram av navnet eller hierarkiet.

En opplisting gir som hovedregel eksempler. Dersom listen er uttømmende, skal det stå uttrykkelig. Hvert eksempel må ligge innenfor temaet. «Alderspensjon» passer under «Pensjon og ytelser ved høy alder». «Tjenestepensjon» kan også gjelde uførhet og dødsfall og blir derfor for vidt som eksempel her.

### Når trengs en avgrensningsmerknad?

Vurder en kort avgrensningsmerknad (`skos:scopeNote`) når brukeren trenger en forklaring av hvordan temaet skal brukes, og eksempler alene gir for lite hjelp. Begynn vurderingen på nivå 1 og 2. Hvordan merknaden publiseres og vises, skal prøves ut. Arbeidsutgave 4 har ingen slike merknader.

## 13. Eksklusjonsmerknader

Bruk **«Omfatter ikke»** (`xkos:exclusionNote`) når det er reell fare for feilklassifisering. Vis så langt som mulig til temaet leseren bør vurdere. Se først om et tydeligere navn eller en bedre plassering vil løse problemet.

En beskrivelse av konsertsalen hører under «Kulturbygg». Merknaden viser leseren videre til «Kulturarrangement» for programmet eller «Konsert» for en enkelt konsert.

## 14. Konsistens

Løs sammenlignbare modelleringsproblemer på samme måte så langt det er faglig grunnlag for det. Se etter tilsvarende valg i andre grener og les begrunnelsene for tidligere beslutninger.

Dokumenter hvorfor et fagområde trenger en annen løsning. Unngå å opprette temaer eller mellomnivåer bare for å gjøre grenene symmetriske.

<a id="15-skos-collections"></a>

## 15. Samlinger

En samling (`skos:Collection`) gir en alternativ inngang til Los. Avklar først plasseringen i hierarkiet. Et tema kan være direkte medlem av flere samlinger og beholder samme plass i hierarkiet.

Hver samling skal ha et kort formål og et kriterium for medlemskap. Bruk samme kriterium ved innmelding, gjennomgang og uttak. Vurder hvert tema for seg.

| Samling | Hva begrunner medlemskap? |
| --- | --- |
| Stat, Fylkeskommune og Kommune | Én konkret offentlig oppgave er tilstrekkelig. Nivået kan for eksempel fatte vedtak, levere tjenester, finansiere eller føre tilsyn. Flere nivåer kan ha oppgaver på samme område. |
| Livshendelser | Temaet dekker et typisk behov for informasjon eller tjenester hos en person i den aktuelle situasjonen. |
| Andre samlinger | Beskriv hvem som trenger å finne temaene samlet, til hvilken oppgave og hvordan redaksjonen skal velge medlemmene. |

En søknadstjeneste merkes med «Barnehageplass». Samlingen «Få barn» viser en livssituasjon der temaet er relevant. «Kommune» viser at kommunen har en konkret oppgave på området. Hvem som leverer akkurat denne tjenesten, oppgis i tjenestekatalogen.

## 16. Stabil identitet og endringshistorikk

Hvert tema skal ha en unik, stabil lokal ID. Temaer som videreføres fra RC1, beholder koden som tekst, med alle innledende nuller. «Visuell kunst» har for eksempel ID `060019`. Hierarkiet leses fra `skos:broader`. Sifrene i koden gir ingen sikker informasjon om dagens plassering.

Den offentlige IRI-en identifiserer temaet i RDF og skal være stabil over tid. Den lokale ID-en skal publiseres med `dct:identifier` uavhengig av hvilket IRI-mønster som velges. I arbeidsutgave 4 inngår koden i IRI-en. Den er ennå ikke publisert som egen egenskap. Endelig IRI-mønster er fortsatt til avklaring.

Et tema som skifter navn eller plassering, beholder identifikatorene når betydningen er uendret. Selv med samme ID kan en flytting endre hvilke ressurser som inngår i et uttrekk. Ved deling, sammenslåing, avvikling eller vesentlig endret innhold skal redaksjonen avklare hva som skjer med identifikatorene og eksisterende merking.

[Endringsloggen for arbeidsutgave 4](https://github.com/Informasjonsforvaltning/los/blob/v4.0.0-rc.1.4/documentation/CHANGELOG.md) illustrerer forskjellen.

- «Universell utforming av IKT» fikk «Digital inkludering» som ny direkte forelder. «Digitalisering og IKT» er fortsatt overordnet. Utgiveren kan beholde merkingen. Et uttrekk som følger hele grenen, finner fortsatt temaet. Et uttrekk som bare henter direkte undertemaer, må kontrolleres.
- «Museum» beholdt ID-en da temaet ble flyttet ut av grenen «Kultur» (nå «Kunst og kultur»). Et uttrekk av hele den tidligere grenen mister «Museum». Etter lanseringen av Los 4.0 ville en slik flytting krevd en ny hovedversjon.
- Etter delingen av «Film og kino» må utgiveren vurdere hver ressurs på nytt og velge «Film», «Kino» eller begge.

## 17. Prinsipper for endringer

Utvikle Los gradvis på grunnlag av dokumenterte behov. Be om en konkret ressurs og en beskrivelse av hva brukeren forsøkte å finne, filtrere eller sammenstille. Skill mellom tre vanlige situasjoner.

- **For lite informasjon om ressursen.** Be utgiveren presisere innholdet før dere velger tema.
- **Et dekkende tema er vanskelig å finne.** Undersøk navnet, plasseringen, alternative betegnelser, merknader, samlinger og søkeløsningen.
- **Brukerne trenger et skille som mangler.** Vurder om det kan løses med flere temaer på samme ressurs, supplerende metadata eller kobling til et annet vokabular. Bruk kriteriene i prinsipp 6 før dere oppretter et nytt tema.

### Versjonering fra første stabile utgave

Velg versjonsnummer ut fra konsekvensene for brukerne. Arbeidsutgavene og versjonskandidatene før Los 4.0 brukes til utprøving.

- **Retting**, for eksempel `4.0.1`. Rett skrivefeil og forbedre oversettelser eller merknader uten å endre betydning, avgrensning eller struktur.
- **Mindre versjon**, for eksempel `4.1.0`. Redaksjonen kan legge til temaer og alternative betegnelser, endre navn uten å endre betydningen, innføre mellomnivåer og flytte temaer. Eksisterende merking skal fortsatt være gyldig, og alle tidligere overordnede temaer skal være bevart etter prinsipp 2.
- **Ny hovedversjon**, for eksempel `5.0.0`. Dette kreves når et tema mister et tidligere overordnet tema, blir avviklet, utgår ved deling eller sammenslåing eller får vesentlig endret betydning. Det samme gjelder endring av eksisterende identifikatorer og endringer i informasjonsmodellen som bryter bakoverkompatibiliteten.

Redaksjonen kan endre «Se også», samlinger, medlemskap og eksterne koblinger i en mindre versjon. Vurder konsekvensene også for forslagene i oppslagstabellen.

### Utgivelsesrytme

Los har to faste utgivelsesvinduer for mindre versjoner, i **mai og november**. Redaksjonen bruker et utgivelsesvindu når det er tilstrekkelig grunnlag for en ny versjon.

Redaksjonen behandler innspill hele året. Rettinger kan publiseres fortløpende og arbeidsutgaver ved behov for faglig kvalitetssikring.

Vesentlige behov, for eksempel en regelverksendring, kan begrunne en utgivelse utenom de faste vinduene. Kravene til varsling følger versjonstypen. Nye hovedversjoner planlegges særskilt sammen med berørte fagmiljøer.

### Varsling av brukerne

Brukerne skal ha tid til å vurdere konsekvensene, gi tilbakemelding og tilpasse egne løsninger. Skill mellom et forhåndsvarsel om en planlagt utgave og en kunngjøring når utgaven er tilgjengelig.

- **Før publisering** skal Digdir varsle om mindre versjoner og nye hovedversjoner. Rettinger krever normalt ikke forhåndsvarsel. Ved ny hovedversjon bør brukerne få prøve en versjonskandidat i god tid før lansering.
- **Ved publisering** skal Digdir kunngjøre alle stabile utgaver. Oppgi versjonsnummer og publiseringsdato, og lenk til Turtle-filen for utgaven, endringsloggen og eventuell migreringsveiledning.

Forhåndsvarselet skal oppgi planlagt versjon og dato, begrunne endringene og vise hvilke temaer som berøres. Forklar hva brukerne kan beholde, hva de bør kontrollere og hva de må endre i merkingen, integrasjonene eller uttrekkene sine. Ved strukturendringer skal varselet opplyse om endringer i direkte forelder og nivå. Vis hvor brukerne kan prøve endringene og gi tilbakemelding.

Den offisielle Los-siden skal vise gjeldende og planlagte utgaver. Brukerne skal kunne abonnere på varsler og kunngjøringer via e-post uten å følge arbeidet i GitHub. I GitHub kan de følge forslag, vurderinger og beslutninger. Se [varslingsfrister og kanaler i sak #623](https://github.com/Informasjonsforvaltning/los/issues/623).

### Tidligere utgaver

Digdir skal gjøre hver publisert versjon av Los tilgjengelig som en uforanderlig Turtle-fil på en permanent, versjonsspesifikk adresse. Digdir skal holde en samlet oversikt over utgavene med versjonsnummer, publiseringsdato, nedlastingslenke, kontrollsum og lenke til endringsloggen. Loggen skal vise hvilke temaer som er avviklet, delt eller slått sammen, og hvilke temaer som eventuelt har erstattet dem.

Skosmos og tilhørende API viser gjeldende versjon. For tidligere utgaver gjelder kravet om varig tilgang selve nedlastingsfilene.

For at merkingen skal kunne etterprøves, må virksomheten bevare koblingen mellom ressursen, temaets identifikator (IRI) og versjonsnummeret til Los-utgaven som ble brukt ved merking. Ved avlevering kan virksomheten oppgi versjonen én gang for hele materialet hvis alle ressursene er merket med samme utgave. Virksomheten bør også bevare betegnelsen med språk eller målform og tidspunktet for merkingen.

<a id="18-forvaltning-av-prinsippene"></a>

## 18. Forvaltning av Los og prinsippene

**Digdir har beslutningsmyndigheten for Los. Referansegruppen er rådgivende.**

- **Produkteieren i Digdir** fastsetter redaksjonens mandat og har ansvar for strategisk retning og finansiering. Produkteieren beslutter vesentlige endringer i formål eller arkitektur og godkjenner nye hovedversjoner etter anbefaling fra redaksjonen og råd fra referansegruppen.
- **Los-redaksjonen i Digdir** tar løpende faglige beslutninger og godkjenner rettinger og mindre versjoner innenfor mandatet. Redaksjonen innhenter råd fra referansegruppen før den avgjør prinsipielle spørsmål om modellering. Den har ansvar for vedlikehold, kvalitetssikring, dokumentasjon, varsling og publisering.
- **Referansegruppen** gir råd om prioriteringer, prinsipielle spørsmål og større endringer. Berørte fagmiljøer bidrar til å kvalitetssikre innholdet. Brukere kan melde behov, kommentere forslag og prøve ut arbeidsutgaver.

### Åpen behandling av endringer

Faglige endringsforslag behandles som hovedregel åpent i GitHub. Redaksjonen dokumenterer hvilke råd den har fått, hvem som tok beslutningen og hva som var begrunnelsen. Det skal være mulig å følge en gjennomført endring fra forslaget til utgaven der den ble publisert.

Prinsippene skal hjelpe redaksjonen å utøve faglig skjønn og begrunne valgene sine. Når praktisk bruk avdekker gjentatte problemer, skal redaksjonen vurdere prinsippene på nytt og dokumentere eventuelle endringer.

### Årlig vurdering av behovet for en større revisjon

Los-redaksjonen skal hvert år vurdere om det er behov for en større revisjon av Los. Vurderingen bygger på erfaringer fra bruk, innmeldte behov og samfunnsutviklingen. Flere innspill om samme fagområde eller endringer i regelverket kan gi grunn til å ta opp spørsmålet tidligere.

Redaksjonen vurderer om behovene kan dekkes innenfor gjeldende hovedversjon. Nye hovedversjoner har ingen fast utgivelsesrytme.

### Utprøving med brukerne

Ved større revisjoner prøver vi både klassifisering og gjenfinning.

1. **Velger virksomhetene samme tema?** La fagpersoner fra ulike virksomheter klassifisere de samme ressursene hver for seg. Sammenlign valgene og undersøk hvorfor de eventuelt er forskjellige.
2. **Finner brukerne ressursene samlet?** La andre prøve å finne dem uten å kjenne utgiveren. Prøv først hierarkiet og deretter søk med egne ord. Skill mellom å finne et tema i vokabularet og å finne merkede ressurser i en katalog.

Velg for eksempel en søknadstjeneste, en opptaksveiledning og et datasett om ventelister fra hver av to kommuner. Velger begge kommunene «Barnehageplass» for alle seks ressursene? Kan en bruker deretter finne de to veiledningene ved å kombinere temaet med et filter for ressurstype?

## Faglig grunnlag

Prinsippene bygger på formålet med Los og erfaringer fra offentlig sektor. Følgende kilder gir støtte til vurderingene.

- [ONS og CDDO om kvalitet i taksonomier](https://www.ons.gov.uk/methodology/classificationsandstandards/taxonomybestpracticeframework) gir spørsmål om brukerbehov, balanse, ansvar og endringer som kan brukes ved større revisjoner.
- [GOV.UK om temainndeling og merking](https://www.gov.uk/government/publications/govuk-topic-taxonomy-principles/govuk-taxonomy-principles) gir råd om avgrensning, forståelige temanavn og valg av nivå. Los bruker antallet undertemaer som grunnlag for utprøving, uten faste tallgrenser.
- [Utkastet til EuroVoc-håndbok](https://publications.europa.eu/resource/cellar/a2723a83-574f-11eb-b59f-01aa75ed71a1.0001.01/DOC_1) drøfter språkforskjeller og plassering i hierarkiet. Hovedregelen om ubestemt entall på norsk er et redaksjonelt valg i Los.
- [W3Cs SKOS-veiledning](https://www.w3.org/TR/skos-primer/) og [SKOS-spesifikasjonen](https://www.w3.org/TR/skos-reference/) beskriver betegnelser, relasjoner, samlinger og koblinger. SKOS tillater flere overordnede temaer. Los har valgt én plass per tema. [XKOS](https://rdf-vocabulary.ddialliance.org/xkos.html) gir egenskapene for «Omfatter» og «Omfatter ikke».

## Redaksjonell arbeidsprosess

Arbeidsprosessen kan utvikles uavhengig av prinsippene. Excel er foreløpig redaksjonell master for vokabularet. Dokumentene vedlikeholdes i Markdown.

### Anbefalt arbeidsrekkefølge

1. Beskriv behovet i en sak med et konkret eksempel. Finn berørte temaer og tidligere vurderinger.
2. Vurder eksisterende løsninger, hvem som deler behovet og hvor varig det er. Avklar hva som hører hjemme i Los og hva som egner seg for et sektorvokabular.
3. Foreslå plassering og avgrensning. Prøv et uttrekk på nivået over. Vurder samlinger, «Se også», eksterne koblinger og konsekvenser for eksisterende merking.
4. Velg navn, alternative betegnelser og nødvendige merknader. Kontroller forståelighet og faglig samsvar på bokmål, nynorsk og engelsk.
5. Avklar hvem som beslutter etter prinsipp 18. Innhent relevante råd og dokumenter beslutningen med begrunnelse. Oppdater Excel-masteren etter hvert som endringene vedtas. Generer og valider Turtle-filen og oppslagstabellen underveis. Samle beslektede endringer i ett endringsforslag i GitHub med lenker til sakene.
6. Fastsett versjonsnummer og planlagt publiseringsdato for den stabile utgaven. Send forhåndsvarsel etter prinsipp 17.
7. Oppdater versjonsnummer, visningsnavn og publiseringsdato i Excel-masteren for hver arbeidsutgave, versjonskandidat og stabil utgave. Generer deretter Turtle-filen og oppslagstabellen på nytt og valider begge filene før publisering.
8. Prøv en arbeidsutgave med fagmiljøer og brukere. Noter utgave, oppgave, resultat og behov for oppfølging. Bruk erfaringene før en samlet versjonskandidat legges fram.
9. Oppdater endringsloggen og kunngjør den stabile utgaven ved publisering. Oppgi hvilke temaer som er nye, flyttet, endret, delt, slått sammen eller tatt ut, og hva utgiverne må gjøre med eksisterende merking.

Når hovedstrukturen er fastlagt, bør redaksjonen begrense strukturendringer til dokumenterte feil og behov som vanskelig kan løses innenfor den etablerte modellen.

## Teknisk kvalitetssikring

Kontroller følgende før publisering. For regler som ennå er under innføring, dokumenteres det som gjenstår for den aktuelle utgaven.

- **Identitet.** Hvert aktivt tema har en unik IRI. Kontroller én unik lokal ID som tekst per tema i `dct:identifier`, med innledende nuller bevart. Sammenlign med forrige utgave.
- **Språk.** Kontroller én foretrukket betegnelse per tema og språk, entydige navn innen hvert språk og samsvar med masteren. I en celle med flere alternative betegnelser er skilletegnet semikolon etterfulgt av mellomrom. Komma kan inngå i en betegnelse. Hver betegnelse skal bli én `skos:altLabel`.
- **Hierarki.** Hovedtemaer har ingen overordnede temaer. Hvert øvrig tema har nøyaktig ett direkte overordnet tema. Kontroller at hierarkiet er fritt for sirkler, og at `skos:broader` og `skos:narrower` samsvarer.
- **Sammenligning med forrige stabile utgave.** Følg `skos:broader` helt til hovedtemaet for hvert eksisterende tema i begge utgaver. Sammenlign identifikatorene, også for temaer som har samme direkte forelder. Innenfor samme hovedversjon skal alle tidligere temaer finnes, og hvert av dem skal fortsatt ligge under alle sine tidligere overordnede temaer.
- **Referanser.** Alle interne referanser peker til eksisterende temaer eller samlinger. Kontroller direkte medlemskap uavhengig av hierarkiet. «Se også» skal være gjensidig og følge avgrensningen i prinsipp 10.
- **Eksterne koblinger.** Kontroller mål, retning og relasjonstype. Prøv oppslag med direkte kobling, med forslag fra et overordnet tema og uten forslag. Kontroller også hvor forslaget kommer fra.
- **Publisering.** Sammenlign de genererte filene med masteren. Prøv søk, plassering, merknader, samlinger og «Se også» i visningen og API-et når arbeidsutgaven er lastet inn.

## Åpne saker som kan påvirke dokumentet

**Vedtatte prinsipper med gjenstående oppfølging**

- [#497 – Merknader](https://github.com/Informasjonsforvaltning/los/issues/497) og [#501 – Lokal ID](https://github.com/Informasjonsforvaltning/los/issues/501) følger opp publisering og kontroll.
- [#474 – EUs datatemaer](https://github.com/Informasjonsforvaltning/los/issues/474) og [#500 – Samlinger](https://github.com/Informasjonsforvaltning/los/issues/500) følger opp koblinger og medlemskap. Behovet for en maskinlesbar samlingstype er fortsatt åpent.

**Utprøving og videre vurdering**

- [#415 – Språklig kvalitetssikring](https://github.com/Informasjonsforvaltning/los/issues/415) og [#749 – Balanse i hierarkiet før RC2](https://github.com/Informasjonsforvaltning/los/issues/749) følger opp navn og struktur.
- [#639 – Utprøving med fagmiljøene](https://github.com/Informasjonsforvaltning/los/issues/639) og [#623 – Versjonering og langsiktig tilgjengelighet](https://github.com/Informasjonsforvaltning/los/issues/623) følger opp bruk og forvaltning over tid. Digdir skal avklare bemanning, finansiering og om Los kan bruke en felles løsning for e-postabonnement.
