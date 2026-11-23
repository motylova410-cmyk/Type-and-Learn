# Type & Learn — lekce z krátkých úryvků

## Záměr

Uživatelka chce z českého textu vytvořit krátkou lekci bez placené AI služby. Pro opisování jsou vhodnější úryvky o 3–5 slovech než celé dlouhé věty. Po vložení textu se lekce spustí rovnou; každé kolo obsahuje jeden vybraný úryvek.

## Zvažované přístupy

1. Online AI umí text přeformulovat, ale vyžaduje externí službu a uživatelka nechce nic platit.
2. Místní jazykový model by nevyžadoval platbu za použití, ale znamená další instalaci a nároky na počítač.
3. Výběr původních úryvků v Pythonu nevyžaduje novou službu ani instalaci modelu. Uživatelka zvolila tento přístup a souhlasila i s neúplnými slovními spojeními.

## Chování aplikace

- Úvodní pole zůstane. Tlačítko spustí lekci **pouze z vybraných úryvků**, nejvýše pěti. Režim procvičení celého vloženého textu se nahradí.
- Každý úryvek bude souvislá část původního českého textu o 3–5 slovech. Může začínat nebo končit uprostřed věty. Okrajovou čárku nebo tečku při takovém řezu odstraníme; vnitřní interpunkce a diakritika zůstanou.
- Vybrané úryvky budou v původním pořadí a nebudou se překrývat. Krátký vstup může vytvořit méně než pět kol. Vstup kratší než tři slova zobrazí srozumitelnou chybu bez zahájení lekce.
- Stávající obrazovka pro opisování, okamžitá oprava překlepu, přechod mezi koly a tlačítko nové lekce zůstanou stejné.

## Výběr v Pythonu

Python vytvoří kandidáty z krátkých souvislých částí textu, odstraní nevhodné řezy končící spojkou či předložkou a zvýhodní výskyty obsahových slov, která se v textu opakují. Z nich vybere nejvýše pět různých úryvků napříč textem. Nejde o porozumění významu jako u jazykového modelu; výběr může některou hlavní myšlenku minout. Výsledek budeme kontrolovat i na dodaném odstavci o ženském cyklu.

## Podmínky dokončení

- Z dodaného odstavce vznikne nejvýše pět kol, každé o 3–5 slovech; nebudou to celé dlouhé věty. Výstup se má podobat odsouhlasenému příkladu: spojení jako „Tyto procesy jsou cyklické“, „menstruaci a ovulaci“ nebo „čtyři charakteristické fáze“. Nemusí být doslova stejný.
- Všechna slova pocházejí ze vstupu a pořadí vybraných úryvků odpovídá pořadí ve vstupu.
- Prázdný nebo příliš krátký vstup zobrazí chybu. Po vytvoření lekce fungují všechna dosavadní kola a opravy.

## Později

Přetažení a nahrání souboru, volba délky úryvků, uložení lekcí a pokročilejší shrnování zůstávají mimo tuto změnu.
