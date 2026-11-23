# Type & Learn — poznámky pro pokračování

**Aktualizace:** 18. 11. 2026

## Rozhodnutí uživatelky

- První verze je místní webová aplikace v Pythonu a Django, pouze pro její počítač.
- Uživatelka vloží krátký český text. Aplikace jej rozdělí na věty; každá věta je jedno kolo.
- Věta je nad psacím polem. Překlep se ukáže okamžitě a před pokračováním se musí smazat. Správně dopsaná věta automaticky přejde na další kolo.
- Věty a index kola se dočasně ukládají do místní SQLite relace. Python ověřuje dokončenou větu a řídí přechody, JavaScript zajišťuje okamžitou zpětnou vazbu.
- V dokončené první verzi nejsou AI shrnutí, nahrávání souborů, historie ani statistiky.
- Po ověření první verze uživatelka určila další směr: lekce pouze z českého textu. Pro první krok text vloží do pole; nejvýše pět vybraných krátkých původních úryvků se bez mezikroku rovnou stane lekcí. Jedno kolo má 3–5 slov. Chce procvičovat pouze tyto úryvky, nikoli celý vložený text. Dlouhé věty se nemají opisovat celé; připouští i neúplná slovní spojení bez tečky. Nechce nic platit ani převyprávění novými slovy. Výběr úryvků má být nenáhodný a vzniknout v Pythonu. Přetažení souboru a možnost volit kratší či delší úryvky chce až později.
- Uživatelka se učí Python, ale nyní si nepřeje zkoušení ani výukové otázky. Ptej se pouze na volby týkající se projektu a provedení, vždy jednou otázkou.

Roadmapa je v [typeandlearn.md](../typeandlearn.md), návrh v [specifikaci](superpowers/specs/2026-11-16-typeandlearn-first-version-design.md) a postup v [plánu](superpowers/plans/2026-11-18-typeandlearn-django-first-version.md).

## Stav aplikace

- Django 6.1.3 je v `pyproject.toml` a `uv.lock`. Projekt má `manage.py`, konfiguraci `typeandlearn_site` a aplikaci `typeandlearn_app`.
- Parser vět je v `typeandlearn_app/sentences.py`.
- Stránky `/`, `/practice/`, `/done/` a formuláře `/start/`, `/complete/`, `/reset/` fungují. Chybný odeslaný text zůstane v poli k opravě.
- `typing.mjs` porovnává každý znak, zvýrazňuje postup, blokuje vložení textu a po správném dopsání odešle formulář. Django před posunem větu porovná znovu.
- Tajný klíč se uchovává místně v `.typeandlearn-secret`, aby relace zůstala použitelná po restartu serveru. Soubor a databáze jsou ignorované Gitem.
- Spuštění a omezení jsou v [README](../typeandlearn_app/README.md).
- Další verze právě přidala `typeandlearn_app/excerpts.py`: ze vloženého textu vybírá nejvýše pět původních úryvků po 3–5 slovech. `start_view` z nich rovnou vytváří lekci a úvodní i cvičicí stránka nyní mluví o úryvcích. Výběr je heuristický, může minout důležité téma.

## Ověření a další krok

- Na stránce opisování je nová statická pomůcka českého QWERTZ prstokladu v `keyboard-guide.svg`. Uživatelka potvrdila, že obrázek vidí a jeho současná podoba je v pořádku.
- Automatické ověření po přidání úryvků a opravách z nezávislé kontroly: 14 Django, 17 Python a 4 Node testy prošly; `manage.py check` je čistý. Živý HTTP průchod ověřil první a druhý úryvek.
- Uživatelka potvrdila, že výběr krátkých úryvků i aplikace celkově fungují podle očekávání. Pro dnešek skončila; při příštím pokračování se jí nejprve zeptat, co chce dělat dál.
