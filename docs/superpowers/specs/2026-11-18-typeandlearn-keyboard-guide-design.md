# Type & Learn — statická pomůcka prstokladu

## Záměr

Uživatelka chce při opisování vidět přehled české klávesnice QWERTZ a rukou, které ukazují prstoklad. Dodaný obrázek slouží jako vizuální inspirace. Pomůcka bude statická: během psaní nebude měnit barvy ani ukazovat další klávesu.

## Zvažované přístupy

- Použít dodaný snímek obrazovky: nejrychlejší, ale obsahuje část rozhraní pro snímání, je malý a nejde dobře upravit.
- Vytvořit vlastní vektorovou ilustraci: čisté ostré popisky, barvy a ruce; lze ji přizpůsobit šířce stránky. Uživatelka zvolila vlastní ilustraci podobného stylu.

## Podoba a umístění

- Na obrazovce opisování bude pod psacím polem a ovládáním statická ilustrace s nadpisem „Prstoklad české klávesnice“.
- Ilustrace ukáže běžné české rozložení QWERTZ: řady kláves včetně českých znaků, mezerník a orientačně širší ovládací klávesy. Výchozí české rozložení Windows ověříme podle [Microsoft Keyboard Layout](https://learn.microsoft.com/en-us/globalization/keyboards/kbdcz.html).
- Každému prstu přiřadíme vlastní barvu. Stejná barva na klávese a prstu ukáže, kterým prstem se klávesa píše. Ruce budou schematické a přehledné, ne fotorealistické.
- Obrázek bude vlastní SVG uložené mezi statickými soubory aplikace. Bude mít čitelný alternativní text a zmenší se podle dostupné šířky stránky bez rozmazání.

## Rozsah a ověření

Změna přidá jen vizuální pomůcku do existující šablony a drobné styly. Nemění kontrolu úhozů, kola ani práci se zdrojovým textem. Ověříme zobrazení na místní stránce a čitelnost popisků; v testu zkontrolujeme, že šablona obrázek obsahuje. Interaktivní zvýrazňování kláves a možnost pomůcku nastavovat jsou mimo tento krok.
