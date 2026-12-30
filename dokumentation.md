---
title: Dokumentation til Tidslinje-værksted
---

# Dokumentation til Tidslinje-værksted

[Åbn Tidslinje-værksted](index.html)

Hele appen er én fil, `index.html`, som åbnes i en browser og virker offline. Intet bliver sendt til en server.

## Sådan bruges den
1. Skriv dato og tekst i punkterne, eller vælg "Indsæt fra tekst".
2. Klik på symbolet ved et punkt for at vælge et andet.
3. Vælg Lodret eller Vandret.
4. Vælg "Kopiér embed-kode", eller gem som SVG, PNG, PDF eller HTML. "Gem projekt" gemmer en fil, der kan åbnes igen.

Det seneste arbejde bliver gemt i browseren på den computer, du bruger. "Ny tidslinje" rydder det. Der kan være op til 40 punkter. Tomme punkter kommer ikke med i den færdige grafik.

## Datoer
"Sortér efter dato" læser fx `4. april 2024`, `fredag den 3. oktober 2025 kl. 8`, `1/2-24`, `2024-04-04`, `maj 2025`, `2024`, `2016-2018`, `sommeren 2023`, `1990'erne` og `kl. 14.30`. Kan en dato ikke læses, siger appen hvilken og ændrer ikke rækkefølgen.

## Lodret
Symbolerne er forbundet af en streg. Fjern fluebenet ved "Streg mellem symbolerne" for at slå den fra.

## Vandret
Op til fire punkter står på én række. Flere fordeles på flere rækker, medmindre du selv vælger antallet.

## Retsstof
- **Paragraf:** lov og regler, fx sigtelse, klage eller anmeldelse.
- **Retssag (vægtskål):** retsmøde, retssag og anke.
- **Dom (hammer):** dom eller kendelse.
- **Fængsel (tremmer):** varetægtsfængsling og afsoning.

## Politik
- **Valg og afstemning (stemmeboks):** valg og afstemninger.
- **Borgmester:** en person med borgmesterkæde.
- **Byråd og politik (rådhus):** byråd, udvalg og Folketing.
- **Aftale (håndtryk):** forlig, konstituering og budgetaftaler.

## Lokalplaner
- **Lokalplan:** et matrikelkort, hvor én grund er fremhævet.
- **Dispensation fra lokalplan:** samme kort, hvor grunden er trukket ud af planen. Ikonet siger ikke, om dispensationen er søgt, givet eller afvist, så det skal stå i teksten.

## Bevægelse
Al bevægelse er slået fra som standard og laves med ren CSS uden script.

**Hele tidslinjen** ("Sådan kommer den frem"):
- **Tegner sig frem, når siden åbnes:** stregen vokser, og punkterne toner frem ét ad gangen. Afspilles én gang. Står grafikken langt nede i artiklen, kan den være færdig, før læseren når den.
- **Kommer frem, når læseren scroller:** punkterne følger scrollet og er alle fremme, når bunden af grafikken er synlig. Scroller læseren op igen, spoler den tilbage. Virker ikke i iframe. Browsere uden understøttelse viser tidslinjen færdig.
- **Afspil** viser bevægelsen i værktøjet. Her afspilles scroll-udgaven som tid.

**Prik, der vandrer langs stregen:** løber fra første til sidste punkt, holder en pause og begynder forfra.

**Det enkelte punkt** (menuen under teksten):
- **Pulserende ring**
- **Blinkende**
- **Levende ikon:** fx blafrende flamme, faldende regn, svingende kran og hammerslag. Ikoner uden egen bevægelse vokser og krymper lidt.

**Tempo** gælder prikken og punkterne: rolig (3 sekunder pr. omgang for punkterne), normal (2) eller hurtig (1,2).

PNG og PDF viser altid den færdige tidslinje. Det samme gør CMS'er, der fjerner `<style>`. Læsere, der har slået animationer fra på deres enhed, ser den også færdig.

## Farver
Paletten er den samme som i Kort-værksted: orange, blå, grøn eller lilla på creme eller hvid bund. Orange på creme er standard. Projekter med de tidligere farver åbnes i standardfarverne.

## Embed-koder
| Type | Brug |
|---|---|
| Tilpasser sig skærmen | Anbefalet. Er pladsen under 600 pixel, vises den smalle, lodrette udgave. Ren HTML og SVG uden script. Fjerner CMS'et `<style>`, vises den brede udgave altid |
| Ren SVG | Kun den viste grafik |
| Iframe | Kun den viste grafik, hvis CMS'et ikke tillader SVG |

## Ret i koden
`VERSION`, `KREDIT` og `FONT` står øverst i scriptet, symbolerne i `IKON` og målene i `FORM`.

## Test
`python3 tests/test.py` kræver Python-pakken `playwright` og Chrome.
