---
layout: default
lang: sk
title: Zásady ochrany súkromia
description: S akými údajmi Miska pracuje, kam ich posiela a aké máte práva.
permalink: /sk/sukromie/
alternate: /privacy/
alternate_cs: /cs/soukromi/
---

# Zásady ochrany súkromia

<p class="meta">Miska · Posledná zmena: 2. 1. 2027</p>

Miska je aplikácia na sledovanie toho, čo jete. Tieto zásady opisujú, s akými údajmi aplikácia pracuje, kam ich posiela a aké máte práva. Stručne: jedlá, váha a profil zostávajú vo vašom telefóne. Von odchádza len to, čo daná funkcia potrebuje: fotka jedla, ktorú chcete analyzovať, text jedla, ktoré poviete nahlas, naskenovaný čiarový kód, hlásenie problému, ktoré pošlete, a technické hlásenia o chybách a anonymné štatistiky používania, ktoré môžete vypnúť. Nezobrazujeme reklamy a údaje nepredávame.

## Kto za údaje zodpovedá

Prevádzkovateľom vašich osobných údajov je Ing. Ivan Procházka, Česká republika, IČO 05190657 („vývojár“, „my“). Kontakt vo všetkých otázkach súkromia: [support@ramoo.cz](mailto:support@ramoo.cz).

## Údaje, ktoré zostávajú v telefóne

Všetko, čo do aplikácie zadáte, sa ukladá len v aplikácii vo vašom telefóne. Patrí sem profil (pohlavie na výpočet, rok narodenia, výška, váha, aktivita, cieľ a denný cieľ), jedlá a poznámky k nim, záznamy váhy a nastavenia. K týmto údajom nemáme prístup a táto verzia aplikácie nemá účet.

- **Záloha Androidu.** Ak máte v nastaveniach telefónu zapnuté zálohovanie, Android môže údaje aplikácie zálohovať do vášho účtu Google, rovnako ako pri iných aplikáciách. Túto zálohu prevádzkuje a šifruje Google a v nastaveniach telefónu ju môžete vypnúť.
- **Súbor zálohy.** Ak si v Nastaveniach uložíte súbor zálohy, obsahuje všetky vaše údaje a nie je šifrovaný. Kde ho uložíte alebo komu ho pošlete, je na vás.
- **Fotky.** Fotky sa neukladajú do galérie. Kópia, ktorú si aplikácia na analýzu vytvorí, sa z telefónu vymaže, len čo výsledok skontrolujete; pri jedle v telefóne zostane 7 dní kópia na prezretie (asi 1024 pixelov) a potom už len malý náhľad (asi 200 × 200 pixelov), ktorý sa vymaže spolu s jedlom. Tieto kópie nie sú súčasťou záloh.

## Údaje, ktoré opúšťajú telefón

### Analýza fotky jedla

Keď odfotíte alebo vyberiete fotku na analýzu, aplikácia ju zmenší (dlhšia strana najviac 1 024 px) a pošle ju šifrovaným spojením na náš server. Ten požiada model umelej inteligencie, aby jedlo rozpoznal a odhadol porcie. Posielame **len fotku**, bez mena, profilu, váhy či iných údajov o vás. Po dokončení analýzy sa fotka vymaže. Na serveri sa neukladá a nepoužíva sa na trénovanie modelov AI.

- Náš server beží u spoločnosti **Supabase** (Supabase Inc.), v dátovom centre v EÚ.
- Model AI je **Gemini** od spoločnosti **Google** (Google Ireland Ltd.). Používame ho cez platené API, ktorého podmienky Googlu nedovoľujú údaje použiť na trénovanie modelov.
- **Keď Gemini nie je dostupný** (napríklad pri výpadku), ide fotka namiesto neho modelu **Claude** od spoločnosti **Anthropic** (Anthropic PBC, USA), ale len ak ste s tým v aplikácii súhlasili. Aj ten používame cez platené API, ktorého podmienky Anthropicu nedovoľujú údaje použiť na trénovanie modelov.

Aby bolo možné analýzy počítať (5 analýz zadarmo na zariadenie, s Premium bez obmedzenia) a chrániť službu pred zneužitím, aplikácia potrebuje ešte toto:

- **Anonymné ID používateľa.** Pri prvom použití náš server vytvorí náhodný identifikátor. Nie je spojený s vaším menom ani e-mailom.
- **Identifikátor zariadenia.** Aplikácia posiela Android ID, ktoré označuje túto aplikáciu vo vašom telefóne. Server ho nikdy neukladá v čitateľnej podobe, len ako jednosmerný kľúčovaný odtlačok (hash). Vďaka tomu sa 5 fotiek zadarmo nedá obnoviť iba vymazaním údajov aplikácie. Nejde o reklamné ID.
- **Overenie aplikácie.** Google Play Integrity potvrdí, že požiadavka prichádza z našej skutočnej aplikácie na skutočnom telefóne.

Server si ukladá len počet a dátum analýz, ich cenu a anonymné ID. Fotky ani výsledky si neukladá.

### Jedlá povedané nahlas

Keď na obrazovke Pridať jedlo ťuknete na **Hovoriť**, prevedie vašu reč na text rozpoznávanie reči priamo v telefóne. Aplikácia zvuk nikdy nenahráva ani neposiela. Kde to telefón vie, žiada o rozpoznanie priamo v telefóne; inak môže reč spracovať na svojich serveroch služba rozpoznávania reči telefónu (na Androide Google) podľa vlastných podmienok tejto služby. Text si pred použitím môžete skontrolovať a opraviť.

Jedno jedlo s množstvom („dva rožky“) sa vyhľadá priamo v telefóne a nič neodchádza. Keď poviete viac jedál naraz, aplikácia pošle šifrovaným spojením na náš server **len text** toho, čo ste povedali, a jazyk, ktorým ste hovorili. Server požiada model umelej inteligencie, aby v texte našiel jedlá a odhadol množstvo. Rovnako ako pri fotke sa neposiela meno, profil, váha ani iné údaje o vás. Text sa na našom serveri neukladá a nepoužíva sa na trénovanie modelov AI.

- Model AI na text je **Claude** od spoločnosti **Anthropic** (Anthropic PBC, USA). Používame ho cez platené API, ktorého podmienky Anthropicu nedovoľujú údaje použiť na trénovanie modelov.
- Aby služba zostala férová a jej náklady pod kontrolou, server vety počíta (asi 10 denne na používateľa) pod anonymným ID opísaným vyššie. Ukladá si len ich počet, čas a cenu, nikdy text ani nájdené jedlá.

### Nutričné etikety

Keď aplikácia naskenovaný výrobok nepozná, môžete odfotiť jeho tabuľku nutričných hodnôt. Aplikácia pošle šifrovaným spojením na náš server **len túto fotku**. Server nechá model **Gemini** od Googlu (pozri vyššie) odpísať vytlačené hodnoty a aplikácia ich vyplní, aby ste ich pred uložením skontrolovali. Po prečítaní sa fotka vymaže; neukladá sa a nepoužíva sa na trénovanie modelov AI. Aby náklady zostali pod kontrolou, server čítania počíta (asi 10 denne na používateľa) pod anonymným ID a ukladá si len ich počet, čas a cenu. Na fotky etikiet sa vzťahuje rovnaký súhlas a rovnaký prepínač **Analýza AI** ako na fotky jedla.

### Skenovanie čiarových kódov

Keď naskenujete čiarový kód balenej potraviny, aplikácia pošle **len kód** priamo službe **Open Food Facts** (nezisková organizácia vo Francúzsku), ktorá vráti nutričné hodnoty výrobku. Ako každý web vidí Open Food Facts IP adresu vášho telefónu. Výrobky, ktoré ste už naskenovali, a výrobky z balíčkov výrobkov v telefóne (pozri nižšie) sa najprv hľadajú priamo v telefóne, takže sa ich kód vôbec neposiela.

### Balíčky výrobkov

Aby sa balené výrobky našli vo vyhľadávaní aj podľa čiarového kódu rýchlo a bez pripojenia, aplikácia pri prvom spustení stiahne z nášho servera (Supabase, EÚ) **balíček výrobkov** vašej krajiny (balené výrobky z Open Food Facts, ktoré sa tam predávajú) a potom hľadá jeho týždennú aktualizáciu. V **Nastaveniach → Údaje a súkromie → Balíčky výrobkov** môžete krajiny pridať alebo odobrať a po dni strávenom v inej krajine vám aplikácia môže ponúknuť balíček tej krajiny. Stiahnutie o vás nič neposiela: všetci dostávajú rovnaké verejné súbory. Ako každý webový server vidí náš server IP adresu vášho telefónu a balíček ktorej krajiny sa sťahuje, a uchováva ich len krátko vo svojich technických záznamoch (logoch). Ktorú krajinu máte ako domovskú, sa určuje priamo v telefóne (podľa SIM, časového pásma a oblasti telefónu) a neposiela sa.

### Predplatné Premium

Premium sa kupuje cez **Google Play**, ktoré zabezpečuje platbu. Údaje o vašej karte nikdy nevidíme. Na overenie, či je predplatné aktívne, používame službu **RevenueCat** (RevenueCat Inc., USA). RevenueCat dostane anonymné ID a údaje o nákupe z Google Play (produkt, dátum, stav predplatného), ale nie vaše meno ani zdravotné údaje.

### Hlásenia o chybách

Keď aplikácia spadne alebo narazí na chybu, pošle technické hlásenie službe **Sentry** (Functional Software Inc.) s uložením v EÚ. Hlásenie obsahuje verziu aplikácie, model telefónu a verziu systému, obrazovku a miesto v kóde, kde chyba nastala, a anonymné ID inštalácie, podľa ktorého sa počíta, koľkých používateľov sa pád týka. **Nikdy neobsahuje** vaše jedlá, názvy potravín, váhu, profil, fotky, čo ste písali alebo hľadali, ani vašu IP adresu. Hlásenia sa posielajú, len ak ich povolíte: aplikácia sa opýta raz, na konci nastavenia. Zmeniť to môžete kedykoľvek v **Nastaveniach → Odosielať hlásenia o chybách**.

### Keď nám napíšete

Ak použijete **Napísať nám**, otvorí sa vaša e-mailová aplikácia. E-mail, ktorý dostaneme, obsahuje vašu adresu, vašu správu a to, čo aplikácia pridá na koniec: verziu aplikácie, systém a jazyk aplikácie. Použijeme ho len na odpoveď a vymažeme ho po vybavení, najneskôr o 2 roky.

### Hlásenie problému

Ak použijete **Nastavenia → Nahlásiť problém**, aplikácia pošle šifrovaným spojením na náš server (Supabase, EÚ) to, čo formulár ukazuje, skôr ako ťuknete na Odoslať: druh problému, váš text, snímku obrazovky, ak ste nejakú vybrali (predtým zmenšenú), a technické údaje vypísané pod formulárom (verziu a zostavenie aplikácie, aktualizáciu aplikácie, systém a jeho verziu, model telefónu, jazyk aplikácie a obrazovku, z ktorej ste prišli). Posiela sa s anonymným ID a identifikátor zariadenia slúži na počítanie hlásení na zariadenie, rovnako ako pri fotkách. Nič ďalšie z telefónu sa nepridáva: žiadne jedlá, váha ani profil, ak ich sami nenapíšete alebo neukážete na snímke, preto, prosím, vynechajte osobné údaje, ktoré zdieľať nechcete. Bez pripojenia hlásenie počká v telefóne a odošle sa, keď aplikáciu nabudúce otvoríte. Hlásenia číta len vývojár, aby našiel a opravil problémy a chýbajúce potraviny; nikdy nie sú verejné, neposielajú sa do Sentry a nepoužívajú sa na trénovanie modelov AI. Denne možno poslať asi 5 hlásení.

### Hľadanie, ktoré nič nenájde

Keď v Pridať jedlo hľadáte potravinu a odídete bez toho, aby ste nejakú vybrali, aplikácia si zapamätá, čo ste napísali, aby sme vedeli, aké potraviny ľuďom chýbajú. Raz denne tieto hľadania pošle na náš server (Supabase, EÚ), najviac 50 za deň: každé s tým, či nič nenašlo, alebo našlo potraviny, ktoré ste nevybrali, s jazykom aplikácie, krajinou podľa oblasti telefónu a dňom. Hľadanie sa najprv prevedie na malé písmená bez diakritiky a hľadania kratšie ako 3 alebo dlhšie ako 40 znakov, len z číslic alebo podobné e-mailovej adrese či telefónnemu číslu sa nikdy neukladajú. Server ukladá len **koľkokrát** sa dané hľadanie v danom jazyku, krajine a dni objavilo, nikdy kto ho zadal: žiadne ID používateľa, identifikátor zariadenia ani čas. Požiadavka používa anonymné ID a identifikátor zariadenia len na kontrolu denného limitu a s hľadaniami sa neukladajú. Deje sa to, len ak to povolíte, keď sa aplikácia na konci nastavenia opýta. Bez pripojenia hľadania počkajú v telefóne najviac týždeň. Vypnúť to môžete v **Nastaveniach → Údaje a súkromie → Pomáhať zlepšovať zoznam jedál**; doteraz neodoslané hľadania sa potom vymažú.

### Štatistiky používania

Aby sme videli, kde ľudia s aplikáciou prestávajú, aplikácia počíta niekoľko krokov svojho používania: prvé spustenie, dokončenie nastavenia, prvé jedlo, prvé jedlo z fotky, prvé povedané jedlo, otvorenie obrazovky Premium, začiatok skúšobnej verzie zadarmo a každý deň, keď aplikáciu otvoríte, s počtom dní od prvého spustenia (presne do 60 dní, potom po týždňoch do jedného roka). Raz denne pošle kroky z predchádzajúcich dní na náš server (Supabase, EÚ), každý s týždňom prvého spustenia (napr. 2026-W51), verziou aplikácie, jazykom aplikácie a krajinou podľa oblasti telefónu. Nič ďalšie sa nepočíta: žiadne obrazovky, ťuknutia, denná doba, jedlá, hodnoty ani hľadania. Server ukladá len **koľko** jednotlivých krokov bolo v danom týždni prvého spustenia, počte dní, verzii, jazyku, krajine a dni doručenia, nikdy kto ich poslal: žiadne ID používateľa, identifikátor zariadenia ani presný čas. Požiadavka používa anonymné ID a identifikátor zariadenia len na kontrolu denného limitu a s počtami sa neukladajú. Deje sa to, len ak to povolíte, keď sa aplikácia na konci nastavenia opýta. Bez pripojenia kroky počkajú v telefóne. Vypnúť to môžete v **Nastaveniach → Údaje a súkromie → Posielať anonymné štatistiky používania**; doteraz neodoslané kroky sa potom vymažú.

### Tento web

Tento web (miska.ramoo.cz) nepoužíva cookies ani písma z iných webov. Beží na **GitHub Pages** (GitHub Inc., USA), ktoré ako každý webový server spracúva vašu IP adresu, aby stránky doručilo a udržalo službu bezpečnú.

Aby sme vedeli, koľko ľudí web navštívi, používame **Cloudflare Web Analytics** (Cloudflare Inc., USA). Krátky skript od Cloudflare mu pošle adresu stránky, stránku, z ktorej ste prišli, druh prehliadača, systému a zariadenia a to, ako rýchlo sa stránka načítala. Do vášho prehliadača nič neukladá a na iných weboch vás nesleduje. Ako každý webový server pritom Cloudflare vidí vašu IP adresu, ale nepoužíva ju na to, aby vás spoznal. My vidíme len súhrny, napríklad počet návštev podľa stránky, krajiny a druhu zariadenia. Aplikácia túto službu nepoužíva.

Naše odkazy do Google Play hovoria, že ste prišli z tohto webu a z ktorej jazykovej verzie, aby nám Google Play mohol ukázať, koľko ľudí odtiaľto prišlo. O vás nehovoria nič.

## Prečo smieme údaje spracúvať (právny základ)

- Poskytovanie aplikácie a jej funkcií vrátane analýzy fotiek, povedaných jedál a Premium: zmluva s vami (čl. 6 ods. 1 písm. b) GDPR).
- Fotky jedla, text povedaných jedál a výsledky analýzy môžu vypovedať o zdraví. Analyzujeme ich preto len s vaším **výslovným súhlasom** (čl. 9 ods. 2 písm. a)), ktorý dáte v aplikácii raz, pred analýzou prvej fotky alebo prvého povedaného jedla. Môžete ho kedykoľvek odvolať prepínačom **Analýza AI** v Nastaveniach → Údaje a súkromie alebo cez Vymazať moje údaje.
- Hlásenie problému: náš oprávnený záujem na oprave aplikácie, o ktorej píšete (čl. 6 ods. 1 písm. f)). Ak to, čo napíšete alebo ukážete, vypovedá o zdraví, posielate to s **výslovným súhlasom** (čl. 9 ods. 2 písm. a)), ktorý dáte ťuknutím na Odoslať; odvolať ho môžete cez Vymazať moje údaje alebo tým, že nám napíšete.
- Hlásenia o chybách, hľadania, ktoré nič nenájdu, a štatistiky používania: váš **súhlas** (čl. 6 ods. 1 písm. a)), ktorý dáte tlačidlom Povoliť, keď sa aplikácia na konci nastavenia opýta, ako to vyžadujú pravidlá na ukladanie a čítanie informácií v telefóne (smernica ePrivacy). Kým ich nepovolíte, nič z toho sa neukladá ani neposiela; súhlas môžete kedykoľvek odvolať tromi prepínačmi v Nastaveniach → Údaje a súkromie. Uložené počty nie sú spojené s vami.
- Limity proti zneužitiu a overenie aplikácie: náš oprávnený záujem na tom, aby aplikácia fungovala a jej náklady zostali pod kontrolou (čl. 6 ods. 1 písm. f)).
- Návštevy tohto webu: náš oprávnený záujem vedieť, či ho ľudia nájdu a čo na ňom čítajú (čl. 6 ods. 1 písm. f)). Namietať môžete tým, že nám napíšete, alebo skript zablokujte v prehliadači; web funguje aj bez neho.

## Ako dlho údaje uchovávame

- Text jedla povedaného nahlas: na našom serveri len počas čítania; neukladá sa.
- Fotky: na našom serveri len počas analýzy; kópia zostane pri jedle v telefóne 7 dní a malý náhľad, kým jedlo nevymažete.
- Denné počty analýz (koľko fotiek, povedaných jedál a fotiek etikiet ste v ten deň poslali): 7 dní.
- Záznamy o analýzach a anonymné ID: kým nepoužijete **Vymazať moje údaje**, alebo 12 mesiacov od chvíle, keď ste aplikáciu naposledy použili; potom ich automaticky vymažeme vrátane záznamu v službe RevenueCat.
- Počet využitých fotiek zadarmo vo vašom telefóne (uložený len ako kľúčovaný odtlačok identifikátora zariadenia): 12 mesiacov od poslednej fotky, aj po Vymazať moje údaje, aby sa vymazaním údajov nedali fotky zadarmo obnoviť.
- Počet fotiek, ktoré poskytovateľ AI odmietol ako závadné, a z toho vyplývajúce pozastavenie fotenia (uložené ako kľúčovaný odtlačok identifikátora zariadenia, nikdy nie fotka): 30 dní od poslednej takej fotky, aj po Vymazať moje údaje. Uchovávame ho, aby sme službu chránili pred zneužitím.
- Hlásenia o chybách: najviac 90 dní v službe Sentry.
- Sťahovanie balíčkov výrobkov: len krátko v technických záznamoch servera.
- Hlásenia problémov: do 180 dní od chvíle, keď ich uzavrieme (opravené, nie je chyba alebo už vieme), alebo kým nepoužijete **Vymazať moje údaje**; snímka obrazovky sa vymaže hneď pri uzavretí hlásenia. Denný počet hlásení: 7 dní.
- Počty hľadaní, ktoré nič nenašli: 12 mesiacov; nie sú spojené s nikým, takže ich Vymazať moje údaje nemôže nájsť. Denný počet odoslaní: 7 dní.
- Štatistiky používania: 24 mesiacov; nie sú spojené s nikým, takže ich Vymazať moje údaje nemôže nájsť. Denný počet odoslaní: 7 dní.
- E-maily podpore: do vybavenia, najviac 2 roky.
- Údaje v telefóne: kým ich nevymažete, neodinštalujete aplikáciu alebo nepoužijete Vymazať moje údaje.
- Návštevy tohto webu: súhrny vidíme v Cloudflare šesť mesiacov dozadu.

## Vymazanie údajov

**Nastavenia → Vymazať moje údaje** vymaže všetky údaje v telefóne aj anonymného používateľa s jeho záznamami a hláseniami problémov na našom serveri vrátane záznamu v službe RevenueCat. Zostane len počet využitých fotiek zadarmo vo vašom telefóne (ako kľúčovaný odtlačok, 12 mesiacov od poslednej fotky), aby sa vymazaním údajov nedali fotky zadarmo obnoviť, a prípadný počet fotiek odmietnutých ako závadné, 30 dní. Aktívne predplatné treba zrušiť v Google Play, na čo vás aplikácia upozorní. Súbory zálohy, ktoré ste si uložili sami, zostanú, takže ich vymažte sami.

## Prenos mimo EÚ

Niektorí poskytovatelia (Anthropic, RevenueCat, Cloudflare a materské spoločnosti Googlu, Supabase a Sentry) sídlia v USA. Prenos sa opiera o rámec EÚ – USA na ochranu osobných údajov (Data Privacy Framework) alebo o štandardné zmluvné doložky Európskej komisie. Všetci títo poskytovatelia spracúvajú údaje len podľa našich pokynov, na základe zmluvy o spracúvaní.

## Vaše práva

Máte právo na prístup k svojim údajom, na ich opravu alebo vymazanie, na obmedzenie spracúvania, na prenosnosť, právo namietať proti spracúvaniu na základe oprávneného záujmu a právo kedykoľvek odvolať súhlas. Keďže aplikácia nemá účet, zvyčajne vás dokážeme rozpoznať len podľa anonymného ID v aplikácii. Väčšinu práv preto uplatníte priamo v aplikácii (Vymazať moje údaje, prepínač hlásení o chybách). S čímkoľvek ďalším nám napíšte na [support@ramoo.cz](mailto:support@ramoo.cz).

Môžete tiež podať sťažnosť dozornému orgánu, na Slovensku Úradu na ochranu osobných údajov Slovenskej republiky (www.dataprotection.gov.sk), alebo v Česku Úradu pre ochranu osobných údajov (www.uoou.gov.cz), ktorý dohliada na nás.

## Deti

Aplikácia je určená ľuďom od 18 rokov.

## Zmeny

Ak sa tieto zásady zmenia, zverejníme novú verziu na tejto adrese s novým dátumom. O dôležitých zmenách vás upozorníme v aplikácii.
