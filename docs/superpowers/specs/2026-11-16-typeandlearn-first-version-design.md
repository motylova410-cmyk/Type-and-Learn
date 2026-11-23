# Type & Learn: návrh první funkční verze

**Stav:** funkční rozsah schválen 16. 11. 2026; technické řešení změněno na Django podle rozhodnutí uživatelky 18. 11. 2026. Navazuje na [zadání a roadmapu](../../../typeandlearn.md).

## Záměr

Uživatelka se učí Python a chce na svém PC procvičovat psaní všemi deseti na vlastním krátkém českém textu. První verze musí umožnit projít celou lekci bez AI služby, API klíče a práce s knihou. Příprava shrnutí z `motivationalInterviewing.txt` patří do další etapy roadmapy.

## Cíle a hranice

- Vložit krátký český text do webové aplikace běžící jen na vlastním počítači.
- Automaticky rozdělit text na věty; každá věta je jedno kolo, bez pevného počtu kol.
- Zobrazit aktuální větu nad psacím polem a kontrolovat psaní po každém znaku včetně mezer, diakritiky a koncového znaménka.
- Při překlepu označit chybu a vyžadovat její opravu klávesou Backspace před pokračováním.
- Po správném dopsání přejít na další větu a po poslední ukázat dokončení.
- Udržet kód malý a vysvětlitelný při vývoji krok za krokem ve VS Code.

Do první verze nepatří automatické shrnutí ani překlad, nahrávání TXT/PDF, ukládání lekcí, účty, rychlost a přesnost psaní, kvízy, virtuální klávesnice ani statistiky. Nejde o výuku prstokladu; první verze řeší opisování a opravu chyb.

## Zvolený postup a alternativy

**Zvolený postup: Django v Pythonu s HTML šablonami a malým JavaScriptem pro opisování.** Django přijme vložený text, použije existující funkci pro dělení vět a během lekce drží věty a index aktuálního kola v místní SQLite relaci. JavaScript v prohlížeči kontroluje jednotlivé úhozy bez síťového požadavku po každém znaku. Po správném dopsání odešle větu Django; Python ji porovná s aktuální cílovou větou, otevře další kolo nebo dokončení a relaci lekce vymaže.

**Zvažovaný Streamlit** měl menší úvodní nastavení, ale okamžitá kontrola psaní vyžadovala vlastní prohlížečovou komponentu. **Zvažovaný Flask** by měl lehčí základ než Django, ale uživatelka si výslovně zvolila Django pro webovou aplikaci v Pythonu. Django přidává více počátečních souborů a nastavení; první verze proto nepoužije účty, administraci ani vlastní datové modely. JavaScript zůstává omezený na psaní po znacích.

## Průchod aplikací

1. Po spuštění se v prohlížeči otevře **obrazovka 1: vložení textu**. Je na ní jediné větší textové pole a tlačítko „Začít procvičovat“.
2. Prázdný text nebo text, ze kterého nelze získat žádnou větu, ukáže srozumitelnou chybu. Mezery na začátku a na konci se ignorují. Více mezer a konců řádků mezi slovy se při přípravě lekce sjednotí na jednu mezeru.
3. Python rozdělí text podle `.`, `?` nebo `!`. Koncové znaménko zůstane v opisované větě. Pokud na konci textu znaménko chybí, poslední část tvoří poslední kolo, aby se neztratila. Dělení má ošetřit běžné české zkratky s tečkou (např. „např.“) a desetinná čísla. V první verzi nebude obrazovka pro ruční opravu rozdělení; při neobvyklém vstupu lze původní text změnit a začít znovu.
4. Po zahájení Django uloží věty a index `0` do místní relace a **obrazovka 1 se nahradí obrazovkou 2: opisování**. Nahoře je pořadí kola a cílová věta, přímo pod ní psací pole. Níže je krátká zpráva o překlepu a jednoduchý průběh věty. Tlačítko „Nová lekce“ je dostupné i během cvičení; smaže rozpracovanou lekci a vrátí první obrazovku. [Odsouhlasený náhled](../../../.superpowers/brainstorm/1043-1794853505/content/typeandlearn-layout-v2.html) ukazuje pořadí prvků, nikoli závazné barvy.
5. Každý napsaný znak se porovná s odpovídajícím znakem věty. Správný úsek se zvýrazní; chybný znak se označí. Po chybě se další znaky nepřijímají, dokud uživatelka chybu nesmaže. Backspace může odstranit i dříve správně napsaný znak. Vložit celý text do psacího pole ze schránky nepůjde, protože cílem je opisování.
6. Po správném dopsání celé věty včetně koncového znaménka JavaScript odešle napsanou větu Django. Django znovu ověří shodu, zvýší index aktuálního kola a zobrazí další větu. Po posledním kole vymaže rozpracovanou lekci z relace a zobrazí „Lekce dokončena“ s možností vložit novou lekci. Obnovení stránky během lekce zobrazí aktuální kolo znovu od začátku. Pokud uživatelka aplikaci opustí, dočasná relace v místní SQLite může zůstat do vypršení a vyčištění; nejde o knihovnu lekcí ani historii výsledků.

## Technické členění

- `typeandlearn_app/sentences.py`: již hotová čistá funkce pro přípravu textu a dělení vět.
- `manage.py` a konfigurační balíček Django: místní spuštění, nastavení SQLite, adres a relací.
- `typeandlearn_app/views.py` a `urls.py`: přijetí textu, validace, práce s relací, ověření dokončené věty a přechod mezi koly.
- `typeandlearn_app/templates/` a `static/`: dvě obrazovky, stránka dokončení a malý JavaScript pro kontrolu úhozů. Text se do stránky vkládá bezpečně jako text, ne jako HTML.
- `typeandlearn_app/README.md`: instalace, místní spuštění ve VS Code, známé hranice dělení vět a krátké ruční ověření.

Konkrétní názvy adres a souborů určí implementační plán. Nejsou potřeba účty ani vlastní datové modely. Žádný text se neposílá externí AI službě; během lekce se dočasně uloží jen v místní SQLite. Volba dalších zkratek je implementační rozhodnutí.

## Podmínky dokončení a ověření

Na místním počítači lze aplikaci spustit podle README a bez změny kódu dokončit lekci s jednou větou i lekci s několika větami. Věta je vždy nad psacím polem; text pro vložení a opisování se zobrazují na dvou navazujících obrazovkách. Čeština a diakritika se porovnávají správně. Tečka, otazník a vykřičník jsou součástí kola, pokud ve vstupu jsou. Chyba se projeví hned po úhozu, další znak ji nemůže přeskočit a po Backspace lze pokračovat. Server odmítne oznámení o dokončení s jiným textem, než je aktuální věta. Po poslední větě se zobrazí dokončení a rozpracovaná lekce zmizí z relace. Prázdný vstup ukáže vysvětlení. Ručně a na úrovni funkce dělení se ověří také běžná zkratka s tečkou, desetinné číslo a text s více řádky.

## Otevřené pro implementaci

Barvy, přesná typografie a konečný seznam podporovaných zkratek může zvolit implementace při zachování odsouhlaseného rozložení. Před implementací není potřeba další produktové rozhodnutí. Pokud test s reálným krátkým textem odhalí chybu v dělení vět, opraví se v rámci první verze.
