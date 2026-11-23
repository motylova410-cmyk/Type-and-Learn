# Type & Learn

Místní webová aplikace v Django pro opisování krátkých úryvků českého textu. Z vloženého textu vybere až pět úryvků po 3–5 slovech. Každý úryvek je jedno kolo: předloha je nahoře a psací pole pod ní.

## Spuštění ve VS Code

Otevři terminál ve složce `Programovani_s_AI\TypeAndLearn` a postupně spusť:

```powershell
uv sync
uv run python manage.py migrate
uv run python manage.py runserver 127.0.0.1:8000
```

V prohlížeči otevři `http://127.0.0.1:8000/`. Server ukončíš v terminálu klávesami `Ctrl+C`.

## Jak aplikace funguje

1. Vlož český text alespoň o třech slovech a klikni na **Vytvořit lekci**. Python z něj vybere až pět krátkých úryvků v původním pořadí.
2. Opisuj zobrazený úryvek. Správně napsaná část se zvýrazní zeleně. Při překlepu se znak zobrazí a další psaní se pozastaví, dokud ho nesmažeš klávesou Backspace.
3. Po správném opsání celého úryvku se automaticky otevře další kolo. Po posledním kole se zobrazí stránka dokončení.
   Pokud máš zapnutý JavaScript, uvidíš také čas od prvního do posledního úhozu včetně přestávek mezi nimi.
4. Tlačítko **Nová lekce** na stránce cvičení zahodí dosavadní průběh a vrátí tě na začátek.

Při vypnutém JavaScriptu lze úryvek napsat a odeslat tlačítkem **Zkontrolovat úryvek**. Pokud v něm je chyba, zůstane v poli k opravě. Na stránce opisování je také statická pomůcka českého QWERTZ prstokladu.

## Kde jsou data

Aplikace běží pouze na tomto počítači. Úryvky a číslo aktuálního kola se dočasně ukládají do místní databáze `db.sqlite3` jako relace prohlížeče. Po dokončení nebo zvolení nové lekce se údaje o lekci z relace odstraní. Opuštěné relace časem vyprší; jejich záznamy lze uklidit příkazem:

```powershell
uv run python manage.py clearsessions
```

## Ověření

```powershell
uv run python manage.py test typeandlearn_app.tests
uv run python -m unittest discover -s tests -v
node --test tests/test_typing.mjs
```

## Omezení

- Výběr úryvků používá jednoduchá pravidla a četnost slov, nikoli porozumění textu. Může minout důležitou myšlenku. Nevytváří nové věty ani převyprávění.
- Vložení PDF či textového souboru zatím není součástí aplikace.
- Dělení vět počítá s tečkou, otazníkem a vykřičníkem; rozpozná desetinná čísla a zkratky `např.`, `tj.` a `tzv.`. Jiné zkratky mohou ovlivnit výběr úryvků.
- Aplikace neuchovává historii ani statistiky po dokončení lekce.
