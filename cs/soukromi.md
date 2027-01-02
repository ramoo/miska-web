---
layout: default
lang: cs
title: Zásady ochrany soukromí
description: S jakými údaji Miska pracuje, kam je posílá a jaká máte práva.
permalink: /cs/soukromi/
alternate: /privacy/
alternate_sk: /sk/sukromie/
alternate_pl: /pl/prywatnosc/
alternate_de: /de/datenschutz/
---

# Zásady ochrany soukromí

<p class="meta">Miska · Poslední změna: 2. 1. 2027</p>

Miska je aplikace pro sledování toho, co jíte. Tyto zásady popisují, s jakými údaji aplikace pracuje, kam je posílá a jaká máte práva. Zkráceně: jídla, váha a profil zůstávají ve vašem telefonu. Ven odchází jen to, co je pro danou funkci potřeba: fotka jídla, kterou chcete analyzovat, text jídla, které řeknete nahlas, naskenovaný čárový kód, hlášení problému, které pošlete, a technická hlášení o pádech a anonymní statistiky používání, které můžete vypnout. Nezobrazujeme reklamy a údaje neprodáváme.

## Kdo za údaje odpovídá

Správcem vašich osobních údajů je Ing. Ivan Procházka, Česká republika, IČO 05190657 („vývojář“, „my“). Kontakt ve všech otázkách soukromí: [support@ramoo.cz](mailto:support@ramoo.cz).

## Údaje, které zůstávají v telefonu

Vše, co do aplikace zadáte, se ukládá jen v aplikaci ve vašem telefonu. Patří sem profil (pohlaví pro výpočet, rok narození, výška, váha, aktivita, cíl a denní cíl), jídla a poznámky k nim, záznamy váhy a nastavení. K těmto údajům nemáme přístup a tato verze aplikace nemá účet.

- **Záloha Androidu.** Pokud máte v nastavení telefonu zapnuté zálohování, může Android data aplikace zálohovat do vašeho účtu Google, stejně jako u jiných aplikací. Tuto zálohu provozuje a šifruje Google a v nastavení telefonu ji můžete vypnout.
- **Soubor se zálohou.** Pokud si v Nastavení uložíte soubor se zálohou, obsahuje všechna vaše data a není šifrovaný. Kde ho uložíte nebo komu ho pošlete, je na vás.
- **Fotky.** Fotky se neukládají do galerie. Kopie, kterou si aplikace pro analýzu vytvoří, se z telefonu smaže, jakmile výsledek zkontrolujete; u jídla v telefonu zůstane 7 dní kopie k prohlédnutí (asi 1024 pixelů) a potom už jen malý náhled (asi 200 × 200 pixelů), který se smaže spolu s jídlem. Tyto kopie nejsou součástí záloh.

## Údaje, které telefon opouštějí

### Analýza fotky jídla

Když vyfotíte nebo vyberete fotku k analýze, aplikace ji zmenší (delší strana nejvýš 1 024 px) a pošle ji šifrovaným spojením na náš server. Ten požádá model umělé inteligence, aby jídlo rozpoznal a odhadl porce. Posíláme **jen fotku**, bez jména, profilu, váhy či jiných údajů o vás. Po dokončení analýzy se fotka smaže. Na serveru se neukládá a nepoužívá se k trénování modelů AI.

- Náš server běží u společnosti **Supabase** (Supabase Inc.), v datovém centru v EU.
- Model AI je **Gemini** od společnosti **Google** (Google Ireland Ltd.). Používáme ho přes placené API, jehož podmínky Googlu nedovolují data použít k trénování modelů.
- **Když Gemini není dostupný** (například při výpadku), jde fotka místo něj modelu **Claude** od společnosti **Anthropic** (Anthropic PBC, USA), ale jen pokud jste s tím v aplikaci souhlasili. Také ho používáme přes placené API, jehož podmínky Anthropicu nedovolují data použít k trénování modelů.

Aby šlo analýzy počítat (5 analýz zdarma na zařízení, s Premium bez omezení) a chránit službu před zneužitím, aplikace potřebuje ještě toto:

- **Anonymní ID uživatele.** Při prvním použití náš server vytvoří náhodný identifikátor. Není spojený s vaším jménem ani e-mailem.
- **Identifikátor zařízení.** Aplikace posílá Android ID, které označuje tuto aplikaci ve vašem telefonu. Server ho nikdy neukládá v čitelné podobě, jen jako jednosměrný klíčovaný otisk (hash). Díky tomu nejde 5 fotek zdarma obnovit pouhým smazáním dat aplikace. Nejde o reklamní ID.
- **Ověření aplikace.** Google Play Integrity potvrdí, že požadavek přichází z naší skutečné aplikace na skutečném telefonu.

Server si ukládá jen počet a datum analýz, jejich cenu a anonymní ID. Fotky ani výsledky si neukládá.

### Jídla řečená nahlas

Když na obrazovce Přidat jídlo klepnete na **Mluvit**, převede vaši řeč na text rozpoznávání řeči přímo v telefonu. Aplikace zvuk nikdy nenahrává ani neposílá. Kde to telefon umí, žádá o rozpoznání přímo v telefonu; jinak může řeč zpracovat na svých serverech služba rozpoznávání řeči telefonu (na Androidu Google) podle vlastních podmínek této služby. Text si před použitím můžete zkontrolovat a opravit.

Jedno jídlo s množstvím („dva rohlíky“) se vyhledá přímo v telefonu a nic neodchází. Když řeknete víc jídel najednou, aplikace pošle šifrovaným spojením na náš server **jen text** toho, co jste řekli, a jazyk, kterým jste mluvili. Server požádá model umělé inteligence, aby v textu našel jídla a odhadl množství. Stejně jako u fotky se neposílá jméno, profil, váha ani jiné údaje o vás. Text se na našem serveru neukládá a nepoužívá se k trénování modelů AI.

- Model AI pro text je **Claude** od společnosti **Anthropic** (Anthropic PBC, USA). Používáme ho přes placené API, jehož podmínky Anthropicu nedovolují data použít k trénování modelů.
- Aby služba zůstala férová a její náklady pod kontrolou, server věty počítá (asi 10 denně na uživatele) pod anonymním ID popsaným výše. Ukládá si jen jejich počet, čas a cenu, nikdy text ani nalezená jídla.

### Nutriční etikety

Když aplikace naskenovaný výrobek nezná, můžete vyfotit jeho tabulku nutričních hodnot. Aplikace pošle šifrovaným spojením na náš server **jen tuto fotku**. Server nechá model **Gemini** od Googlu (viz výše) opsat vytištěné hodnoty a aplikace je vyplní, abyste je před uložením zkontrolovali. Po přečtení se fotka smaže; neukládá se a nepoužívá se k trénování modelů AI. Aby náklady zůstaly pod kontrolou, server čtení počítá (asi 10 denně na uživatele) pod anonymním ID a ukládá si jen jejich počet, čas a cenu. Na fotky etiket se vztahuje stejný souhlas a stejný přepínač **Analýza AI** jako na fotky jídla.

### Skenování čárových kódů

Když naskenujete čárový kód balené potraviny, aplikace pošle **jen kód** přímo službě **Open Food Facts** (nezisková organizace ve Francii), která vrátí nutriční hodnoty výrobku. Jako každý web vidí Open Food Facts IP adresu vašeho telefonu. Výrobky, které jste už naskenovali, a výrobky z balíčků výrobků v telefonu (viz níže) se nejdřív hledají přímo v telefonu, takže se jejich kód vůbec neposílá.

### Balíčky výrobků

Aby se balené výrobky našly ve vyhledávání i podle čárového kódu rychle a bez připojení, aplikace při prvním spuštění stáhne z našeho serveru (Supabase, EU) **balíček výrobků** vaší země (balené výrobky z Open Food Facts, které se tam prodávají) a pak hledá jeho týdenní aktualizaci. V **Nastavení → Data a soukromí → Balíčky výrobků** můžete země přidat nebo odebrat a po dni stráveném v jiné zemi vám aplikace může nabídnout balíček té země. Stažení o vás nic neposílá: všichni dostávají stejné veřejné soubory. Jako každý webový server vidí náš server IP adresu vašeho telefonu a balíček které země se stahuje, a uchovává je jen krátce ve svých technických záznamech (lozích). Kterou zemi máte jako domovskou, se určuje přímo v telefonu (podle SIM, časového pásma a oblasti telefonu) a neposílá se.

### Předplatné Premium

Premium se kupuje přes **Google Play**, které zajišťuje platbu. Údaje o vaší kartě nikdy nevidíme. K ověření, zda je předplatné aktivní, používáme službu **RevenueCat** (RevenueCat Inc., USA). RevenueCat dostane anonymní ID a údaje o nákupu z Google Play (produkt, datum, stav předplatného), ale ne vaše jméno ani zdravotní údaje.

### Hlášení o pádech

Když aplikace spadne nebo narazí na chybu, pošle technické hlášení službě **Sentry** (Functional Software Inc.) s uložením v EU. Hlášení obsahuje verzi aplikace, model telefonu a verzi systému, obrazovku a místo v kódu, kde chyba nastala, a anonymní ID instalace, podle kterého se počítá, kolika uživatelů se pád týká. **Nikdy neobsahuje** vaše jídla, názvy potravin, váhu, profil, fotky, co jste psali nebo hledali, ani vaši IP adresu. Hlášení se posílají, jen pokud je povolíte: aplikace se zeptá jednou, na konci nastavení. Změnit to můžete kdykoli v **Nastavení → Odesílat hlášení o pádech**.

### Když nám napíšete

Pokud použijete **Napsat nám**, otevře se vaše e-mailová aplikace. E-mail, který dostaneme, obsahuje vaši adresu, vaši zprávu a to, co aplikace přidá na konec: verzi aplikace, systém a jazyk aplikace. Použijeme ho jen k odpovědi a smažeme ho po vyřízení, nejpozději za 2 roky.

### Hlášení problému

Pokud použijete **Nastavení → Nahlásit problém**, aplikace pošle šifrovaným spojením na náš server (Supabase, EU) to, co formulář ukazuje, než klepnete na Odeslat: druh problému, váš text, snímek obrazovky, pokud jste nějaký vybrali (předtím zmenšený), a technické údaje vypsané pod formulářem (verzi a sestavení aplikace, aktualizaci aplikace, systém a jeho verzi, model telefonu, jazyk aplikace a obrazovku, ze které jste přišli). Posílá se s anonymním ID a identifikátor zařízení slouží k počítání hlášení na zařízení, stejně jako u fotek. Nic dalšího z telefonu se nepřidává: žádná jídla, váha ani profil, pokud je sami nenapíšete nebo neukážete na snímku, proto prosím vynechte osobní údaje, které sdílet nechcete. Bez připojení hlášení počká v telefonu a odešle se, až aplikaci příště otevřete. Hlášení čte jen vývojář, aby našel a opravil problémy a chybějící potraviny; nikdy nejsou veřejná, neposílají se do Sentry a nepoužívají se k trénování AI modelů. Denně lze poslat asi 5 hlášení.

### Hledání, které nic nenajde

Když v Přidat jídlo hledáte potravinu a odejdete, aniž byste nějakou vybrali, aplikace si zapamatuje, co jste napsali, abychom věděli, jaké potraviny lidem chybějí. Jednou denně tato hledání pošle na náš server (Supabase, EU), nejvýš 50 za den: každé s tím, jestli nic nenašlo, nebo našlo potraviny, které jste nevybrali, s jazykem aplikace, zemí podle oblasti telefonu a dnem. Hledání se nejdřív převede na malá písmena bez diakritiky a hledání kratší než 3 nebo delší než 40 znaků, jen z číslic, nebo podobná e-mailové adrese či telefonnímu číslu se nikdy neukládají. Server ukládá jen **kolikrát** se dané hledání v daném jazyce, zemi a dni objevilo, nikdy kdo ho zadal: žádné ID uživatele, identifikátor zařízení ani čas. Požadavek používá anonymní ID a identifikátor zařízení jen ke kontrole denního limitu a s hledáními se neukládají. Děje se to, jen pokud to povolíte, když se aplikace na konci nastavení zeptá. Bez připojení hledání počkají v telefonu nejvýš týden. Vypnout to můžete v **Nastavení → Data a soukromí → Pomáhat vylepšovat seznam jídel**; dosud neodeslaná hledání se pak smažou.

### Statistiky používání

Abychom viděli, kde lidé s aplikací přestávají, počítá aplikace několik kroků svého používání: první spuštění, dokončení nastavení, první jídlo, první jídlo z fotky, první řečené jídlo, otevření obrazovky Premium, začátek zkušební verze zdarma a každý den, kdy aplikaci otevřete, s počtem dní od prvního spuštění (přesně do 60 dní, pak po týdnech do jednoho roku). Jednou denně pošle kroky z předchozích dní na náš server (Supabase, EU), každý s týdnem prvního spuštění (např. 2026-W51), verzí aplikace, jazykem aplikace a zemí podle oblasti telefonu. Nic dalšího se nepočítá: žádné obrazovky, klepnutí, denní doba, jídla, hodnoty ani hledání. Server ukládá jen **kolik** jednotlivých kroků bylo v daném týdnu prvního spuštění, počtu dní, verzi, jazyku, zemi a dni doručení, nikdy kdo je poslal: žádné ID uživatele, identifikátor zařízení ani přesný čas. Požadavek používá anonymní ID a identifikátor zařízení jen ke kontrole denního limitu a s počty se neukládají. Děje se to, jen pokud to povolíte, když se aplikace na konci nastavení zeptá. Bez připojení kroky počkají v telefonu. Vypnout to můžete v **Nastavení → Data a soukromí → Posílat anonymní statistiky používání**; dosud neodeslané kroky se pak smažou.

### Tento web

Tento web (miska.ramoo.cz) nepoužívá cookies ani písma z jiných webů. Běží na **GitHub Pages** (GitHub Inc., USA), které jako každý webový server zpracovává vaši IP adresu, aby stránky doručilo a udrželo službu bezpečnou.

Abychom věděli, kolik lidí web navštíví, používáme **Cloudflare Web Analytics** (Cloudflare Inc., USA). Krátký skript od Cloudflare mu pošle adresu stránky, stránku, ze které jste přišli, druh prohlížeče, systému a zařízení a to, jak rychle se stránka načetla. Do vašeho prohlížeče nic neukládá a na jiných webech vás nesleduje. Jako každý webový server přitom Cloudflare vidí vaši IP adresu, ale nepoužívá ji k tomu, aby vás poznal. My vidíme jen souhrny, například počet návštěv podle stránky, země a druhu zařízení. Aplikace tuto službu nepoužívá.

Naše odkazy do Google Play říkají, že jste přišli z tohoto webu a z které jazykové verze, aby nám Google Play mohl ukázat, kolik lidí odsud přišlo. O vás neříkají nic.

## Proč smíme údaje zpracovávat (právní základ)

- Poskytování aplikace a jejích funkcí, včetně analýzy fotek, řečených jídel a Premium: smlouva s vámi (čl. 6 odst. 1 písm. b) GDPR).
- Fotky jídla, text řečených jídel a výsledky analýzy mohou vypovídat o zdraví. Analyzujeme je proto jen s vaším **výslovným souhlasem** (čl. 9 odst. 2 písm. a)), který dáte v aplikaci jednou, před analýzou první fotky nebo prvního řečeného jídla. Můžete ho kdykoli odvolat přepínačem **Analýza AI** v Nastavení → Data a soukromí, nebo přes Smazat moje data.
- Hlášení problému: náš oprávněný zájem na opravě aplikace, o které píšete (čl. 6 odst. 1 písm. f)). Pokud to, co napíšete nebo ukážete, vypovídá o zdraví, posíláte to s **výslovným souhlasem** (čl. 9 odst. 2 písm. a)), který dáte klepnutím na Odeslat; odvolat ho můžete přes Smazat moje data nebo tím, že nám napíšete.
- Hlášení o pádech, hledání, které nic nenajde, a statistiky používání: váš **souhlas** (čl. 6 odst. 1 písm. a)), který dáte tlačítkem Povolit, když se aplikace na konci nastavení zeptá, jak to vyžadují pravidla pro ukládání a čtení informací v telefonu (směrnice ePrivacy, v Česku § 89 odst. 3 zákona o elektronických komunikacích). Dokud je nepovolíte, nic z toho se neukládá ani neposílá; souhlas můžete kdykoli odvolat třemi přepínači v Nastavení → Data a soukromí. Uložené počty nejsou spojené s vámi.
- Limity proti zneužití a ověření aplikace: náš oprávněný zájem na tom, aby aplikace fungovala a její náklady zůstaly pod kontrolou (čl. 6 odst. 1 písm. f)).
- Návštěvy tohoto webu: náš oprávněný zájem vědět, jestli ho lidé najdou a co na něm čtou (čl. 6 odst. 1 písm. f)). Námitku můžete vznést tím, že nám napíšete, nebo skript zablokujte v prohlížeči; web funguje i bez něj.

## Jak dlouho údaje uchováváme

- Text jídla řečeného nahlas: na našem serveru jen po dobu čtení; neukládá se.
- Fotky: na našem serveru jen po dobu analýzy; kopie zůstane u jídla v telefonu 7 dní a malý náhled, dokud jídlo nesmažete.
- Denní počty analýz (kolik fotek, řečených jídel a fotek etiket jste ten den poslali): 7 dní.
- Záznamy o analýzách a anonymní ID: dokud nepoužijete **Smazat moje data**, nebo 12 měsíců od chvíle, kdy jste aplikaci naposledy použili; pak je automaticky smažeme, včetně záznamu ve službě RevenueCat.
- Počet využitých fotek zdarma ve vašem telefonu (uložený jen jako klíčovaný otisk identifikátoru zařízení): 12 měsíců od poslední fotky, i po Smazat moje data, aby se smazáním dat nedaly fotky zdarma obnovit.
- Počet fotek, které poskytovatel AI odmítl jako závadné, a z toho plynoucí pozastavení focení (uložené jako klíčovaný otisk identifikátoru zařízení, nikdy ne fotka): 30 dní od poslední takové fotky, i po Smazat moje data. Uchováváme ho, abychom službu chránili před zneužitím.
- Hlášení o pádech: nejvýš 90 dní ve službě Sentry.
- Stahování balíčků výrobků: jen krátce v technických záznamech serveru.
- Hlášení problému: do 180 dní od chvíle, kdy je uzavřeme (opraveno, není chyba nebo už víme), nebo dokud nepoužijete **Smazat moje data**; snímek obrazovky se smaže hned při uzavření hlášení. Denní počet hlášení: 7 dní.
- Počty hledání, která nic nenašla: 12 měsíců; nejsou spojené s nikým, takže je Smazat moje data nemůže najít. Denní počet odeslání: 7 dní.
- Statistiky používání: 24 měsíců; nejsou spojené s nikým, takže je Smazat moje data nemůže najít. Denní počet odeslání: 7 dní.
- E-maily podpoře: do vyřízení, nejvýš 2 roky.
- Data v telefonu: dokud je nesmažete, neodinstalujete aplikaci nebo nepoužijete Smazat moje data.
- Návštěvy tohoto webu: souhrny vidíme v Cloudflare šest měsíců zpět.

## Smazání údajů

**Nastavení → Smazat moje data** smaže všechna data v telefonu i anonymního uživatele s jeho záznamy a hlášeními problémů na našem serveru, včetně záznamu ve službě RevenueCat. Zůstane jen počet využitých fotek zdarma ve vašem telefonu (jako klíčovaný otisk, 12 měsíců od poslední fotky), aby se smazáním dat nedaly fotky zdarma obnovit, a případný počet fotek odmítnutých jako závadné, 30 dní. Aktivní předplatné je potřeba zrušit v Google Play, na což vás aplikace upozorní. Soubory se zálohou, které jste si uložili sami, zůstanou, takže je smažte sami.

## Předávání mimo EU

Někteří poskytovatelé (Anthropic, RevenueCat, Cloudflare a mateřské společnosti Googlu, Supabase a Sentry) sídlí v USA. Předání se opírá o rámec EU–USA pro ochranu osobních údajů (Data Privacy Framework) nebo o standardní smluvní doložky Evropské komise. Všichni tito poskytovatelé zpracovávají údaje jen podle našich pokynů, na základě smlouvy o zpracování.

## Vaše práva

Máte právo na přístup ke svým údajům, na jejich opravu nebo výmaz, na omezení zpracování, na přenositelnost, právo vznést námitku proti zpracování na základě oprávněného zájmu a právo kdykoli odvolat souhlas. Protože aplikace nemá účet, obvykle vás dokážeme rozpoznat jen podle anonymního ID v aplikaci. Většinu práv proto uplatníte přímo v aplikaci (Smazat moje data, přepínač hlášení o pádech). S čímkoli dalším nám napište na [support@ramoo.cz](mailto:support@ramoo.cz).

Můžete také podat stížnost u dozorového úřadu, Úřadu pro ochranu osobních údajů (www.uoou.gov.cz).

## Děti

Aplikace je určena lidem od 18 let.

## Změny

Pokud se tyto zásady změní, zveřejníme novou verzi na této adrese s novým datem. O důležitých změnách vás upozorníme v aplikaci.
