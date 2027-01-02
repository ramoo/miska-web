---
layout: default
lang: de
title: Datenschutzerklärung
description: Mit welchen Daten Miska arbeitet, wohin sie gehen und welche Rechte du hast.
permalink: /de/datenschutz/
alternate: /privacy/
alternate_cs: /cs/soukromi/
---

# Datenschutzerklärung

<p class="meta">Miska · Letzte Änderung: 02.01.2027</p>

Miska ist eine App, mit der du im Blick behältst, was du isst. Diese Erklärung sagt, mit welchen Daten die App arbeitet, wohin sie gehen und welche Rechte du hast. Kurz gesagt: Deine Mahlzeiten, dein Gewicht und dein Profil bleiben auf deinem Handy. Nach außen geht nur, was eine Funktion braucht: das Foto einer Mahlzeit, das du analysieren lassen möchtest, der Text einer Mahlzeit, die du laut sagst, ein gescannter Barcode, eine Problemmeldung, die du sendest, sowie technische Absturzberichte und anonyme Nutzungszahlen, die du ausschalten kannst. Wir zeigen keine Werbung und verkaufen keine Daten.

## Wer verantwortlich ist

Verantwortlich für deine personenbezogenen Daten ist Ing. Ivan Procházka, Tschechien, IČO 05190657 („Anbieter“, „wir“). Kontakt für alle Fragen zum Datenschutz: [support@ramoo.cz](mailto:support@ramoo.cz).

## Daten, die auf deinem Handy bleiben

Alles, was du eingibst, wird nur in der App auf deinem Handy gespeichert. Dazu gehören dein Profil (Geschlecht für die Berechnung, Geburtsjahr, Größe, Gewicht, Aktivität, Gewichtsplan und Tagesziel), deine Mahlzeiten und die Notizen dazu, deine Gewichtseinträge und deine Einstellungen. Wir haben keinen Zugriff auf diese Daten, und in dieser Version der App gibt es kein Konto.

- **Android-Sicherung.** Wenn die Sicherung in den Einstellungen deines Handys eingeschaltet ist, kann Android die Daten der App in deinem Google-Konto sichern, wie bei anderen Apps auch. Google betreibt und verschlüsselt diese Sicherung, und du kannst sie in den Einstellungen des Handys ausschalten.
- **Sicherungsdatei.** Wenn du in den Einstellungen eine Sicherungsdatei speicherst, enthält sie alle deine Daten und ist nicht verschlüsselt. Wo du sie aufbewahrst oder wohin du sie schickst, entscheidest du.
- **Fotos.** Fotos werden nicht in deiner Galerie gespeichert. Die Kopie, die die App für die Analyse anlegt, wird vom Handy gelöscht, sobald du das Ergebnis prüfst; eine Kopie zum Ansehen (etwa 1024 Pixel) bleibt 7 Tage lang bei der Mahlzeit auf dem Handy, danach nur noch ein kleines Vorschaubild (etwa 200 × 200 Pixel), das mit der Mahlzeit gelöscht wird. Diese Kopien sind nicht Teil der Sicherungen.

## Daten, die dein Handy verlassen

### Analyse eines Fotos

Wenn du ein Foto zur Analyse aufnimmst oder auswählst, verkleinert die App es (längere Seite höchstens 1.024 px) und sendet es über eine verschlüsselte Verbindung an unseren Server, der ein KI-Modell bittet, das Essen zu erkennen und die Portionen zu schätzen. Wir senden **nur das Foto**, ohne Namen, Profil, Gewicht oder andere Daten über dich. Nach der Analyse wird das Foto gelöscht. Es wird nicht auf dem Server gespeichert und nicht zum Trainieren von KI-Modellen verwendet.

- Unser Server läuft bei **Supabase** (Supabase Inc.), in einem Rechenzentrum in der EU.
- Das KI-Modell ist **Gemini** von **Google** (Google Ireland Ltd.), genutzt über die kostenpflichtige API, deren Bedingungen es Google nicht erlauben, die Daten zum Trainieren seiner Modelle zu verwenden.
- **Wenn Gemini nicht verfügbar ist** (zum Beispiel bei einem Ausfall), geht das Foto stattdessen an **Claude** von **Anthropic** (Anthropic PBC, USA), aber nur, wenn du dem in der App zugestimmt hast. Auch dieses Modell nutzen wir über die kostenpflichtige API, deren Bedingungen es Anthropic nicht erlauben, die Daten zum Trainieren seiner Modelle zu verwenden.

Um die Fotoanalysen zu zählen (5 kostenlose Analysen pro Gerät, mit Premium unbegrenzt) und den Dienst vor Missbrauch zu schützen, braucht die App außerdem:

- **Eine anonyme Nutzerkennung.** Bei der ersten Nutzung erstellt unser Server eine zufällige Kennung. Sie ist nicht mit deinem Namen oder deiner E-Mail-Adresse verknüpft.
- **Eine Gerätekennung.** Die App sendet die Android-ID, die diese App auf deinem Handy bezeichnet. Der Server speichert sie nie in lesbarer Form, sondern nur als Einweg-Hash mit Schlüssel, damit sich die 5 kostenlosen Fotos nicht einfach durch Löschen der App-Daten erneuern lassen. Es ist nicht die Werbe-ID.
- **Eine Prüfung der App.** Google Play Integrity bestätigt, dass die Anfrage von unserer echten App auf einem echten Handy kommt.

Der Server behält nur Anzahl und Datum der Analysen, ihre Kosten und die anonyme Nutzerkennung. Er behält keine Fotos und keine Ergebnisse.

### Gesprochene Mahlzeiten

Wenn du unter „Essen hinzufügen“ auf **Sprechen** tippst, wandelt die Spracherkennung deines Handys das Gesagte in Text um. Die App nimmt nie Ton auf und sendet auch keinen. Sie bittet um die Erkennung auf dem Handy selbst, wo das Handy das unterstützt; sonst kann der Sprachdienst des Handys (auf Android Google) die Sprache auf seinen Servern verarbeiten, nach den eigenen Bedingungen dieses Dienstes. Du kannst den Text prüfen und korrigieren, bevor du ihn übernimmst.

Ein einzelnes Lebensmittel mit Menge („zwei Brötchen“) wird auf dem Handy gesucht, und nichts davon verlässt es. Wenn du mehrere Lebensmittel auf einmal sagst, sendet die App über eine verschlüsselte Verbindung **nur den Text** des Gesagten und die Sprache, in der du gesprochen hast, an unseren Server, der ein KI-Modell bittet, die Lebensmittel zu finden und die Mengen zu schätzen. Wie beim Foto gehen kein Name, kein Profil, kein Gewicht und keine anderen Daten über dich mit. Der Text wird nicht auf unserem Server gespeichert und nicht zum Trainieren von KI-Modellen verwendet.

- Das KI-Modell für den Text ist **Claude** von **Anthropic** (Anthropic PBC, USA), genutzt über die kostenpflichtige API, deren Bedingungen es Anthropic nicht erlauben, die Daten zum Trainieren seiner Modelle zu verwenden.
- Damit der Dienst fair bleibt und seine Kosten im Rahmen, zählt der Server die Sätze (etwa 10 am Tag pro Person) mit der oben beschriebenen anonymen Nutzerkennung. Er behält nur Anzahl und Zeit der Sätze und ihre Kosten, nie den Text oder die gefundenen Lebensmittel.

### Nährwertetiketten

Wenn die App ein gescanntes Produkt nicht kennt, kannst du seine Nährwerttabelle fotografieren. Die App sendet **nur dieses Foto** über eine verschlüsselte Verbindung an unseren Server, der das Modell **Gemini** von Google (wie oben) die gedruckten Werte abschreiben lässt, und füllt sie für dich aus, damit du sie vor dem Speichern prüfen kannst. Nach dem Lesen wird das Foto gelöscht; es wird nicht gespeichert und nicht zum Trainieren von KI-Modellen verwendet. Damit die Kosten im Rahmen bleiben, zählt der Server die gelesenen Etiketten (etwa 10 am Tag pro Person) mit der anonymen Nutzerkennung und behält nur Anzahl, Zeit und Kosten. Für Fotos von Etiketten gelten dieselbe Einwilligung und derselbe Schalter **KI-Analyse** wie für Fotos von Mahlzeiten.

### Scannen von Barcodes

Wenn du den Barcode eines verpackten Lebensmittels scannst, sendet die App **nur den Code** direkt an **Open Food Facts** (eine gemeinnützige Organisation in Frankreich), das die Nährwerte des Produkts zurückgibt. Wie jede Website sieht Open Food Facts die IP-Adresse deines Handys. Produkte, die du schon gescannt hast, und die Produkte der Produktpakete auf deinem Handy (siehe unten) werden zuerst auf dem Handy gesucht, ihr Code wird also gar nicht gesendet.

### Produktpakete

Damit verpackte Produkte in der Suche und per Barcode schnell und ohne Verbindung gefunden werden, lädt die App beim ersten Start ein **Produktpaket** deines Landes (die dort verkauften verpackten Produkte von Open Food Facts) von unserem Server (Supabase, EU) herunter und sucht danach nach der wöchentlichen Aktualisierung des Pakets. Unter **Einstellungen → Daten und Datenschutz → Produktpakete** kannst du Länder hinzufügen oder entfernen, und nach einem Tag in einem anderen Land kann die App dir das Paket dieses Landes anbieten. Ein Download sendet nichts über dich: Alle bekommen dieselben öffentlichen Dateien. Wie jeder Webserver sieht unser Server die IP-Adresse deines Handys und welches Länderpaket heruntergeladen wird, und behält sie nur kurze Zeit in seinen technischen Protokollen. Welches Land dein Heimatland ist, wird auf dem Handy ermittelt (aus SIM-Karte, Zeitzone und Region des Handys) und nicht gesendet.

### Premium-Abo

Premium kaufst du über **Google Play**, das die Zahlung abwickelt. Wir sehen nie deine Kartendaten. Um zu prüfen, ob ein Abo aktiv ist, nutzen wir **RevenueCat** (RevenueCat Inc., USA). RevenueCat erhält die anonyme Nutzerkennung und die Kaufdaten von Google Play (Produkt, Datum, Stand des Abos), aber weder deinen Namen noch deine Gesundheitsdaten.

### Absturzberichte

Wenn die App abstürzt oder auf einen Fehler stößt, sendet sie einen technischen Bericht an **Sentry** (Functional Software Inc.), gespeichert in der EU. Der Bericht enthält die Version der App, Modell und Systemversion des Handys, den Bildschirm und die Stelle im Code, an der der Fehler auftrat, und eine anonyme Installationskennung, mit der wir zählen, wie viele Menschen ein Absturz betrifft. Er enthält **nie** deine Mahlzeiten, Namen von Lebensmitteln, dein Gewicht, dein Profil, Fotos, was du eingegeben oder gesucht hast, oder deine IP-Adresse. Absturzberichte werden nur gesendet, wenn du es erlaubst: Die App fragt einmal, am Ende der Einrichtung. Du kannst das jederzeit unter **Einstellungen → Absturzberichte senden** ändern.

### Wenn du uns schreibst

Wenn du **Schreib uns** nutzt, öffnet sich deine E-Mail-App. Die E-Mail, die wir erhalten, enthält deine Adresse, deine Nachricht und das, was die App am Ende ergänzt: die Version der App, das System und die App-Sprache. Wir nutzen sie nur, um dir zu antworten, und löschen sie, wenn die Sache erledigt ist, spätestens nach 2 Jahren.

### Problemmeldungen

Wenn du **Einstellungen → Problem melden** nutzt, sendet die App über eine verschlüsselte Verbindung an unseren Server (Supabase, EU), was das Formular zeigt, bevor du auf „Senden“ tippst: die Art des Problems, deinen Text, den Screenshot, falls du einen ausgewählt hast (vorher verkleinert), und die technischen Angaben unter dem Formular (Version und Build der App, das App-Update, System und Systemversion, Modell des Handys, App-Sprache und der Bildschirm, von dem du kommst). Die Meldung geht mit der anonymen Nutzerkennung, und die Gerätekennung zählt die Meldungen pro Gerät, wie bei den Fotos. Sonst wird nichts vom Handy ergänzt: keine Mahlzeiten, kein Gewicht und kein Profil, außer du schreibst sie oder zeigst sie im Screenshot; lass also bitte persönliche Angaben weg, die du nicht teilen möchtest. Ohne Verbindung wartet die Meldung auf dem Handy und wird beim nächsten Öffnen der App gesendet. Nur der Anbieter liest die Meldungen, um Probleme und fehlende Lebensmittel zu finden und zu beheben; sie sind nie öffentlich, gehen nicht an Sentry und werden nicht zum Trainieren von KI-Modellen verwendet. Pro Tag lassen sich etwa 5 Meldungen senden.

### Suchen, die nichts finden

Wenn du unter „Essen hinzufügen“ ein Lebensmittel suchst und gehst, ohne eines auszuwählen, merkt sich die App, was du eingegeben hast, damit wir erfahren, welche Lebensmittel fehlen. Einmal am Tag sendet sie diese Suchen an unseren Server (Supabase, EU), höchstens 50 am Tag: jede mit der Angabe, ob sie nichts oder nur Lebensmittel gefunden hat, die du nicht ausgewählt hast, der App-Sprache, dem Land der Region des Handys und dem Tag. Eine Suche wird vorher in Kleinbuchstaben ohne Akzente umgewandelt; Suchen mit weniger als 3 oder mehr als 40 Zeichen, nur aus Ziffern oder mit Ähnlichkeit zu einer E-Mail-Adresse oder Telefonnummer werden nie gespeichert. Der Server speichert nur, **wie oft** jede Suche pro Sprache, Land und Tag vorkam, nie von wem: keine Nutzerkennung, keine Gerätekennung und keine Uhrzeit. Die Anfrage nutzt die anonyme Nutzerkennung und die Gerätekennung nur, um das Tageslimit zu prüfen; sie werden nicht mit den Suchen gespeichert. Das geschieht nur, wenn du es erlaubst, wenn die App am Ende der Einrichtung fragt. Ohne Verbindung warten die Suchen höchstens eine Woche auf dem Handy. Du kannst das unter **Einstellungen → Daten und Datenschutz → Lebensmittelliste verbessern** ausschalten; noch nicht gesendete Suchen werden dann gelöscht.

### Nutzungszahlen

Damit wir sehen, an welcher Stelle Menschen die App nicht weiter nutzen, zählt sie einige Schritte ihrer eigenen Nutzung: den ersten Start, das Ende der Einrichtung, die erste Mahlzeit, die erste Mahlzeit aus einem Foto, die erste gesprochene Mahlzeit, das Öffnen des Premium-Bildschirms, den Beginn der Probezeit und jeden Tag, an dem du die App öffnest, mit der Zahl der Tage seit dem ersten Start (genau bis 60 Tage, danach in Wochen bis zu einem Jahr). Einmal am Tag sendet sie die Schritte der Vortage an unseren Server (Supabase, EU), jeden mit der Woche des ersten Starts (z. B. 2026-W51), der Version der App, der App-Sprache und dem Land der Region des Handys. Sonst wird nichts gezählt: keine Bildschirme, kein Tippen, keine Uhrzeiten, Mahlzeiten, Werte oder Suchen. Der Server speichert nur, **wie viele** der einzelnen Schritte es pro Woche des ersten Starts, Zahl der Tage, Version, Sprache, Land und Tag des Eingangs gab, nie von wem: keine Nutzerkennung, keine Gerätekennung und keine genaue Uhrzeit. Die Anfrage nutzt die anonyme Nutzerkennung und die Gerätekennung nur, um das Tageslimit zu prüfen; sie werden nicht mit den Zahlen gespeichert. Das geschieht nur, wenn du es erlaubst, wenn die App am Ende der Einrichtung fragt. Ohne Verbindung warten die Schritte auf dem Handy. Du kannst das unter **Einstellungen → Daten und Datenschutz → Anonyme Nutzungszahlen teilen** ausschalten; noch nicht gesendete Schritte werden dann gelöscht.

### Diese Website

Diese Website (miska.ramoo.cz) verwendet keine Cookies und keine Schriften von anderen Websites. Sie läuft auf **GitHub Pages** (GitHub Inc., USA), das wie jeder Webserver deine IP-Adresse verarbeitet, um die Seiten auszuliefern und den Dienst sicher zu halten.

Damit wir wissen, wie viele Menschen die Website besuchen, nutzen wir **Cloudflare Web Analytics** (Cloudflare Inc., USA). Ein kleines Skript von Cloudflare sendet die Adresse der Seite, die Seite, von der du kommst, die Art des Browsers, des Systems und des Geräts und wie schnell die Seite geladen wurde. Es speichert nichts in deinem Browser und folgt dir nicht auf andere Websites. Wie jeder Webserver sieht Cloudflare dabei deine IP-Adresse, nutzt sie aber nicht, um dich wiederzuerkennen. Wir sehen nur Summen, zum Beispiel die Zahl der Besuche nach Seite, Land und Art des Geräts. Die App nutzt diesen Dienst nicht.

Unsere Links zu Google Play sagen, dass du von dieser Website kommst und aus welcher Sprachversion, damit Google Play uns zeigen kann, wie viele Menschen von hier kamen. Über dich sagen sie nichts.

## Warum wir die Daten verarbeiten dürfen (Rechtsgrundlage)

- Bereitstellung der App und ihrer Funktionen, auch der Fotoanalyse, der gesprochenen Mahlzeiten und von Premium: der Vertrag mit dir (Art. 6 Abs. 1 Buchst. b DSGVO).
- Fotos von Mahlzeiten, der Text gesprochener Mahlzeiten und die Ergebnisse der Analyse können Angaben über die Gesundheit verraten. Wir analysieren sie nur mit deiner **ausdrücklichen Einwilligung** (Art. 9 Abs. 2 Buchst. a), die du in der App einmal gibst, bevor das erste Foto oder die erste gesprochene Mahlzeit analysiert wird. Du kannst sie jederzeit mit dem Schalter **KI-Analyse** unter Einstellungen → Daten und Datenschutz oder mit „Meine Daten löschen“ widerrufen.
- Problemmeldungen: unser berechtigtes Interesse, die App zu verbessern, zu der du uns schreibst (Art. 6 Abs. 1 Buchst. f). Wenn das, was du schreibst oder zeigst, Angaben über die Gesundheit verrät, sendest du es mit deiner **ausdrücklichen Einwilligung** (Art. 9 Abs. 2 Buchst. a), die du mit dem Tippen auf „Senden“ gibst; du kannst sie mit „Meine Daten löschen“ oder mit einer Nachricht an uns widerrufen.
- Absturzberichte, Suchen, die nichts finden, und Nutzungszahlen: deine **Einwilligung** (Art. 6 Abs. 1 Buchst. a), die du mit „Erlauben“ gibst, wenn die App am Ende der Einrichtung fragt, wie es die Regeln zum Speichern und Auslesen von Informationen auf deinem Handy verlangen (ePrivacy-Richtlinie, in Deutschland § 25 TDDDG, in Österreich § 165 Abs. 3 TKG 2021). Bevor du sie erlaubst, wird nichts davon gespeichert oder gesendet; du kannst die Einwilligung jederzeit mit den drei Schaltern unter Einstellungen → Daten und Datenschutz widerrufen. Die gespeicherten Zahlen sind nicht mit dir verknüpft.
- Limits gegen Missbrauch und die Prüfung der App: unser berechtigtes Interesse, dass die App funktioniert und ihre Kosten im Rahmen bleiben (Art. 6 Abs. 1 Buchst. f).
- Besuche dieser Website: unser berechtigtes Interesse zu wissen, ob Menschen sie finden und was sie lesen (Art. 6 Abs. 1 Buchst. f). Du kannst widersprechen, indem du uns schreibst, oder das Skript in deinem Browser blockieren; die Website funktioniert auch ohne.

## Wie lange wir Daten behalten

- Der Text einer gesprochenen Mahlzeit: auf unserem Server nur, während er gelesen wird; er wird nicht gespeichert.
- Fotos: auf unserem Server nur für die Dauer der Analyse; eine Kopie bleibt 7 Tage lang bei der Mahlzeit auf deinem Handy und ein kleines Vorschaubild, bis die Mahlzeit gelöscht wird.
- Tageszahlen der Analysen (wie viele Fotos, gesprochene Mahlzeiten und Fotos von Etiketten du an dem Tag gesendet hast): 7 Tage.
- Aufzeichnungen über Analysen und die anonyme Nutzerkennung: bis du **Meine Daten löschen** nutzt oder bis du die App 12 Monate lang nicht genutzt hast; dann löschen wir sie automatisch, auch den Eintrag bei RevenueCat.
- Die Zahl der genutzten kostenlosen Fotos auf deinem Handy (nur als Hash der Gerätekennung mit Schlüssel gespeichert): 12 Monate nach dem letzten Foto, auch nach „Meine Daten löschen“, damit das Löschen die kostenlosen Fotos nicht erneuert.
- Die Zahl der Fotos, die der KI-Anbieter als schädlich abgelehnt hat, und eine dadurch ausgelöste Pause für Fotos (als Hash der Gerätekennung mit Schlüssel gespeichert, nie das Foto): 30 Tage nach dem letzten solchen Foto, auch nach „Meine Daten löschen“. Wir behalten sie, um den Dienst vor Missbrauch zu schützen.
- Absturzberichte: höchstens 90 Tage bei Sentry.
- Downloads von Produktpaketen: nur kurze Zeit in den technischen Protokollen des Servers.
- Problemmeldungen: bis 180 Tage, nachdem wir sie abgeschlossen haben (behoben, kein Fehler oder schon bekannt), oder bis du **Meine Daten löschen** nutzt; ein Screenshot wird gelöscht, sobald die Meldung abgeschlossen ist. Die Tageszahl der Meldungen: 7 Tage.
- Zahlen der Suchen, die nichts gefunden haben: 12 Monate; sie sind mit niemandem verknüpft, „Meine Daten löschen“ kann sie also nicht finden. Die Tageszahl der Sendungen: 7 Tage.
- Nutzungszahlen: 24 Monate; sie sind mit niemandem verknüpft, „Meine Daten löschen“ kann sie also nicht finden. Die Tageszahl der Sendungen: 7 Tage.
- E-Mails an den Support: bis die Sache erledigt ist, höchstens 2 Jahre.
- Daten auf dem Handy: bis du sie löschst, die App löschst oder „Meine Daten löschen“ nutzt.
- Besuche dieser Website: Wir sehen die Summen der letzten sechs Monate bei Cloudflare.

## Deine Daten löschen

**Einstellungen → Meine Daten löschen** löscht alle Daten auf dem Handy und die anonyme Nutzerkennung mit ihren Aufzeichnungen und Problemmeldungen auf unserem Server, auch den Eintrag bei RevenueCat. Es bleiben nur die Zahl der genutzten kostenlosen Fotos auf deinem Handy (als Hash mit Schlüssel, 12 Monate nach dem letzten Foto), damit das Löschen die kostenlosen Fotos nicht erneuert, und gegebenenfalls die Zahl der als schädlich abgelehnten Fotos, 30 Tage lang. Ein laufendes Abo musst du bei Google Play kündigen; die App weist dich darauf hin. Sicherungsdateien, die du selbst gespeichert hast, bleiben unberührt, lösche sie also selbst.

## Übermittlung außerhalb der EU

Einige Anbieter (Anthropic, RevenueCat, Cloudflare und die Mutterunternehmen von Google, Supabase und Sentry) haben ihren Sitz in den USA. Die Übermittlung stützt sich auf den EU-US-Datenschutzrahmen (Data Privacy Framework) oder auf die Standardvertragsklauseln der Europäischen Kommission. Alle diese Anbieter verarbeiten die Daten nur nach unseren Weisungen, auf Grundlage eines Vertrags zur Auftragsverarbeitung.

## Deine Rechte

Du hast das Recht auf Auskunft über deine Daten, auf Berichtigung oder Löschung, auf Einschränkung der Verarbeitung, auf Datenübertragbarkeit, auf Widerspruch gegen eine Verarbeitung aufgrund eines berechtigten Interesses und darauf, eine Einwilligung jederzeit zu widerrufen. Weil die App kein Konto hat, können wir dich meist nur über die anonyme Kennung in der App erkennen. Die meisten Rechte übst du deshalb direkt in der App aus („Meine Daten löschen“, der Schalter für Absturzberichte). Für alles andere schreib an [support@ramoo.cz](mailto:support@ramoo.cz).

Du kannst dich auch bei einer Aufsichtsbehörde beschweren: in Deutschland bei der Datenschutzbehörde deines Bundeslandes ([Liste der Behörden](https://www.bfdi.bund.de/DE/Service/Anschriften/Laender/Laender-node.html)), in Österreich bei der Datenschutzbehörde (www.dsb.gv.at) oder in Tschechien beim Amt für den Schutz personenbezogener Daten (Úřad pro ochranu osobních údajů, www.uoou.gov.cz), das für uns zuständig ist.

## Kinder

Die App ist für Personen ab 18 Jahren bestimmt.

## Änderungen

Wenn sich diese Erklärung ändert, veröffentlichen wir die neue Fassung unter dieser Adresse mit neuem Datum. Über wichtige Änderungen informieren wir dich in der App.
