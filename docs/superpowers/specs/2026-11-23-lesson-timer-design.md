# Čas lekce — návrh

## Záměr

Po dokončení lekce ukázat jednoduchý uplynulý čas od prvního úhozu v prvním úryvku do posledního správného úhozu v posledním úryvku. Čas běží nepřetržitě, včetně přestávek mezi úhozy. Uživatelka chce tuto změnu provést na samostatné větvi jako první cvičení s Gitem.

## Rozsah

- Čas se spustí při prvním ručním vstupu do psacího pole, nikoli při vytvoření lekce.
- Po dokončení posledního úryvku se na stránce „Lekce dokončena“ zobrazí čas v minutách a sekundách.
- Přechody mezi úryvky a obnovení stránky během lekce čas nevynulují.
- Nová lekce začne s novým měřením. Při dokončení se starý čas vyčistí.
- Pokud se opisování dokončí bez JavaScriptu, lekce funguje dál a stránka dokončení jen neuvede čas.
- Změna nezavádí historii, WPM ani ukládání výsledků po skončení relace.

## Možnosti provedení

1. **Prohlížeč:** JavaScript při prvním úhozu uloží začátek do `sessionStorage` pro aktuální lekci. Při posledním správném úhozu vypočítá délku a pošle ji ve formuláři do Django. Výhoda: bez dalšího serverového požadavku při psaní. Nevýhoda: čas se nepřenáší do jiné karty nebo zařízení.
2. **Server:** první úhoz odešle požadavek do Django, které uloží začátek do relace. Výhoda: začátek je na serveru. Nevýhoda: nový endpoint a čekání na požadavek při prvním úhozu.

Pro místní aplikaci volíme první možnost. Django přidělí každé nové lekci identifikátor, aby se uložený začátek jiné lekce nepoužil omylem. Přijatý čas ověří jako nezáporné číslo v rozumném rozsahu a zobrazí ho pouze po úspěšném dokončení lekce.

## Ověření

Vyzkoušet lekci s více úryvky, obnovení stránky během lekce, novou lekci po resetu a dokončení bez JavaScriptu. Automatické testy pokryjí předání a zobrazení času a správné nastavení začátku a konce při psaní.
