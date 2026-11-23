# Projekt: Type & Learn – AI aplikace pro učení a psaní všemi deseti

Chci vytvořit aplikaci v **Pythonu**, která propojí AI zpracování knih a PDF dokumentů s výukou psaní všemi deseti a zapamatováním získaných znalostí.

Jsem začátečník v Pythonu a projekt chci realizovat postupně jako součást svého učení programování s AI.

## Hlavní princip aplikace

1. **Nahrání dokumentu:** Uživatel nahraje knihu nebo rozsáhlé PDF (například odbornou literaturu, psychologii nebo studijní materiály).
2. **AI zpracování:** Aplikace získá text dokumentu, rozdělí ho na kapitoly a pomocí AI vytvoří věcně přesné shrnutí hlavních myšlenek.
3. **Generování lekcí:** Shrnutí rozdělí na krátké, smysluplné lekce vhodné k opisování.
4. **Trénink psaní všemi deseti:** Uživatel opisuje vygenerované texty. Aplikace v reálném čase zvýrazňuje správné znaky a překlepy.
5. **Ověření znalostí:** Po dokončení lekce aplikace nabídne krátký kvíz zaměřený na pochopení a zapamatování obsahu.
6. **Statistiky:** Aplikace sleduje rychlost psaní (WPM), přesnost, nejčastější chyby, dokončené lekce a pokrok v čase.

## Požadované funkce

- Knihovna nahraných dokumentů a vytvořených lekcí.
- AI shrnutí s možností nastavit úroveň podrobnosti.
- Zpracování dlouhých PDF po částech, ideálně se zachováním odkazů na zdrojové stránky.
- Trenažér s českou diakritikou a podporou českého rozložení klávesnice.
- Virtuální klávesnice zobrazující správný prstoklad.
- Okamžitá zpětná vazba při psaní.
- Měření času, rychlosti a přesnosti.
- Krátké znalostní kvízy po lekcích.
- Ukládání výsledků a vizualizace pokroku.

## Navrhované technologie

- **Python** – hlavní programovací jazyk.
- **Django** – místní webová aplikace; zvoleno pro první verzi 18. 11. 2026.
- **PyMuPDF** – extrakce textu z PDF.
- **AI API** – shrnování dokumentů a generování lekcí.
- **SQLite** – ukládání dokumentů, lekcí a statistik.
- **HTML/CSS/JavaScript** – interaktivní trenažér psaní a virtuální klávesnice podle potřeby.

## Postup vývoje — roadmapa

Stav: etapa Teď upřesněna a schválena (16. 11. 2026); další etapy jsou orientační. Časové termíny zatím neurčujeme; další etapa začne po ověření předchozí.

### Teď — opsat vlastní český text po větách

**Problém:** Uživatelka chce začít trénovat psaní všemi deseti na krátkém českém textu, ale nemá jednoduchý místní trenažér, který ji provede po větách a nechá opravit překlepy.

**Výsledek pro uživatelku:** Na svém počítači otevře webovou aplikaci, vloží vlastní krátký český text do textového pole a procvičí ho po větách. Každá věta tvoří jedno kolo; počet kol se odvíjí od vloženého textu. Chybný znak je okamžitě vidět a před pokračováním se opraví.

**Nejmenší funkční rozsah:** místní webová aplikace v Pythonu se dvěma navazujícími obrazovkami: první má textové pole pro vložení krátkého textu, druhá zobrazuje aktuální větu nahoře a psací pole přímo pod ní. Aplikace rozdělí text na věty, zobrazí pořadí kola, poskytne zpětnou vazbu po znacích včetně diakritiky, po správném dokončení přejde na další větu a po posledním kole ukáže dokončení. Spuštění bude popsané krok za krokem pro VS Code.

**Podmínky dokončení:** Uživatelka zvládne vložit vlastní krátký text a dokončit všechna kola bez zásahu do kódu. Počet kol odpovídá počtu vět. Chybně napsaný znak nemůže přeskočit; po opravě lze pokračovat. Čeština a diakritika fungují správně. Chybějící nebo nevhodný vstup má srozumitelnou zprávu. Funkčnost ověříme ručně na krátkých českých textech s různým počtem vět.

**Vývoj po ověřitelných krocích:** spuštění místní webové stránky → vložení textu a rozdělení na věty → jedno kolo opisování → oprava překlepů → přechod mezi koly a dokončení.

**Odložené části:** automatické shrnutí, AI služba a API klíč, nahrávání TXT a PDF, práce s knihou `motivationalInterviewing.txt`, ukládání lekcí, měření rychlosti a přesnosti, historie, kvízy, virtuální klávesnice a prstoklad.

### Další — vytvořit lekci z krátkých úryvků českého textu

**Výsledek pro uživatelku:** Uživatelka vloží český text a aplikace z něj bez placené služby vybere krátké důležité úryvky. Ty se rovnou stanou lekcí k opisování.

**Nejbližší rozsah:** Vložení českého textu do textového pole, výběr nejvýše pěti krátkých úryvků v Pythonu a okamžité zahájení lekce pouze z nich. Jedno kolo má 3–5 slov. Úryvek může být celá krátká věta nebo neúplné slovní spojení bez tečky. Slova se zachovají podle zdroje a vybrané úryvky zůstanou v původním pořadí. Text se neposílá externí službě a není potřeba API klíč. Pravidla výběru ještě upřesníme.

**Signál úspěchu:** Uživatelka vloží český text a bez ručního přepisování začne opisovat krátké úryvky. Každý pochází ze zdroje, výběr není náhodný a dlouhé původní věty nevytvářejí dlouhá kola.

**Závislost:** Trenažér z etapy Teď musí být použitelný i bez automatického vytváření textu.

### Později — sledovat pokrok a rozšířit práci s dokumenty

**Výsledek pro uživatelku:** Může se k lekcím vracet, sledovat zlepšení v psaní a ověřovat zapamatování obsahu.

**Možné výstupy:** uložení lekcí a výsledků do místní databáze, měření času, WPM a přesnosti, historie a přehled pokroku, kvízy, analýza překlepů, virtuální klávesnice a prstoklad, volba kratších nebo delších vět ve shrnutí, přetažení a nahrání dalších typů souborů včetně PDF, práce se zdrojovými stránkami, knihovna dokumentů. OCR pro skeny jen podle skutečné potřeby.

**Signál úspěchu:** Uživatelka porovná dva pokusy po novém spuštění aplikace; kvízové odpovědi a shrnutí z dokumentů mají dohledatelný zdroj. Přesný výpočet metrik a pořadí rozšíření upřesníme podle zkušenosti s první verzí.

### Upřesnění první verze

- Aplikaci postavíme v Pythonu s Django; malá část v JavaScriptu zajistí okamžitou kontrolu každého úhozu. Django bude řídit kola a během lekce dočasně držet text a aktuální kolo v místní SQLite relaci.
- Tečka, otazník a vykřičník jsou součástí opisované věty. Automatické dělení má ošetřit běžné zkratky a desetinná čísla; samostatná obrazovka pro opravu rozdělení nebude.
- Po překlepu je nutné chybný znak smazat před pokračováním. Rozložení obou obrazovek a podmínky dokončení popisuje [návrh první verze](docs/superpowers/specs/2026-11-16-typeandlearn-first-version-design.md); [plán pro Django](docs/superpowers/plans/2026-11-18-typeandlearn-django-first-version.md) navazuje na již hotovou funkci pro dělení vět.

## Důležité požadavky

- Aplikace bude primárně pro použití na mém počítači.
- Preferuji jednoduché, přehledné a moderní rozhraní.
- Chci rozumět tomu, co programujeme, ne pouze kopírovat hotový kód.
- AI shrnutí musí být věrné zdrojovému dokumentu a nesmí si vymýšlet informace.
- Počítej s limity AI, náklady na API, ochranou nahraných dokumentů a autorskými právy.
- Nepřidávej zbytečnou složitost před dokončením základní funkční verze.

## Tvoje role

Buď můj technický mentor a spolupracovník při vývoji.

Nezačínej okamžitě psát celou aplikaci. Nejprve navrhni realistickou architekturu, strukturu projektu a nejmenší funkční MVP. Vysvětli, které části jsou jednoduché, které technicky náročnější a proč.

Potom mě provázej implementací krok za krokem ve VS Code s využitím Pythonu a AI asistenta. Každou fázi chceme otestovat před pokračováním na další.
