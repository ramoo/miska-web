---
layout: default
lang: pl
title: Polityka prywatności
description: Z jakimi danymi pracuje Miska, dokąd je wysyła i jakie masz prawa.
permalink: /pl/prywatnosc/
alternate: /privacy/
alternate_cs: /cs/soukromi/
---

# Polityka prywatności

<p class="meta">Miska · Ostatnia zmiana: 2.01.2027</p>

Miska to aplikacja do śledzenia tego, co jesz. Ta polityka opisuje, z jakimi danymi pracuje aplikacja, dokąd je wysyła i jakie masz prawa. W skrócie: twoje posiłki, waga i profil zostają w twoim telefonie. Na zewnątrz trafia tylko to, czego potrzebuje dana funkcja: zdjęcie posiłku, które chcesz przeanalizować, tekst posiłku, który mówisz na głos, zeskanowany kod kreskowy, zgłoszenie problemu, które wysyłasz, oraz techniczne raporty o błędach i anonimowe statystyki użycia, które możesz wyłączyć. Nie wyświetlamy reklam i nie sprzedajemy danych.

## Kto odpowiada za dane

Administratorem twoich danych osobowych jest Ing. Ivan Procházka, Czechy, IČO 05190657 („twórca”, „my”). Kontakt we wszystkich sprawach prywatności: [support@ramoo.cz](mailto:support@ramoo.cz).

## Dane, które zostają w telefonie

Wszystko, co wpisujesz, jest zapisywane tylko w aplikacji w twoim telefonie. Należą do tego twój profil (płeć do obliczeń, rok urodzenia, wzrost, waga, aktywność, cel i dzienny cel), posiłki i notatki do nich, wpisy wagi i ustawienia. Nie mamy dostępu do tych danych, a ta wersja aplikacji nie ma konta.

- **Kopia zapasowa Androida.** Jeśli w ustawieniach telefonu masz włączoną kopię zapasową, Android może zapisywać dane aplikacji na twoim koncie Google, tak jak w przypadku innych aplikacji. Tę kopię prowadzi i szyfruje Google, a w ustawieniach telefonu możesz ją wyłączyć.
- **Plik kopii zapasowej.** Jeśli zapiszesz w Ustawieniach plik kopii zapasowej, zawiera on wszystkie twoje dane i nie jest szyfrowany. Gdzie go przechowujesz lub komu wysyłasz, zależy od ciebie.
- **Zdjęcia.** Zdjęcia nie są zapisywane w galerii. Kopia, którą aplikacja tworzy do analizy, jest usuwana z telefonu, gdy tylko sprawdzisz wynik; przy posiłku zostaje w telefonie przez 7 dni kopia do obejrzenia (około 1024 pikseli), a potem już tylko mała miniatura (około 200 × 200 pikseli), która znika razem z posiłkiem. Te kopie nie są częścią kopii zapasowych.

## Dane, które opuszczają telefon

### Analiza zdjęcia posiłku

Gdy robisz lub wybierasz zdjęcie do analizy, aplikacja je zmniejsza (dłuższy bok najwyżej 1024 px) i wysyła szyfrowanym połączeniem na nasz serwer, który prosi model sztucznej inteligencji o rozpoznanie jedzenia i oszacowanie porcji. Wysyłamy **tylko zdjęcie**, bez imienia, profilu, wagi czy innych danych o tobie. Po zakończeniu analizy zdjęcie jest usuwane. Nie jest przechowywane na serwerze i nie służy do trenowania modeli AI.

- Nasz serwer działa w **Supabase** (Supabase Inc.), w centrum danych w UE.
- Model AI to **Gemini** firmy **Google** (Google Ireland Ltd.), używany przez płatne API, którego warunki nie pozwalają Google wykorzystywać danych do trenowania modeli.
- **Gdy Gemini jest niedostępny** (na przykład podczas awarii), zdjęcie trafia zamiast niego do modelu **Claude** firmy **Anthropic** (Anthropic PBC, USA), ale tylko jeśli zgodzisz się na to w aplikacji. Jest on również używany przez płatne API, którego warunki nie pozwalają Anthropic wykorzystywać danych do trenowania modeli.

Aby liczyć analizy zdjęć (5 darmowych analiz na urządzenie, bez limitu z Premium) i chronić usługę przed nadużyciami, aplikacja potrzebuje jeszcze:

- **Anonimowego identyfikatora użytkownika.** Przy pierwszym użyciu nasz serwer tworzy losowy identyfikator. Nie jest powiązany z twoim imieniem ani adresem e-mail.
- **Identyfikatora urządzenia.** Aplikacja wysyła Android ID, który oznacza tę aplikację w twoim telefonie. Serwer nigdy nie przechowuje go w czytelnej postaci, tylko jako jednokierunkowy skrót z kluczem (hash), więc 5 darmowych zdjęć nie da się odnowić samym wyczyszczeniem danych aplikacji. To nie jest identyfikator reklamowy.
- **Weryfikacji aplikacji.** Google Play Integrity potwierdza, że żądanie pochodzi z naszej prawdziwej aplikacji na prawdziwym telefonie.

Serwer przechowuje tylko liczbę i datę analiz, ich koszt i anonimowy identyfikator. Nie przechowuje zdjęć ani wyników.

### Posiłki mówione na głos

Gdy na ekranie Dodaj posiłek stukniesz **Powiedz**, rozpoznawanie mowy w telefonie zamienia to, co mówisz, na tekst. Aplikacja nigdy nie nagrywa ani nie wysyła dźwięku. Tam, gdzie telefon to obsługuje, prosi o rozpoznanie w samym telefonie; w przeciwnym razie usługa mowy telefonu (na Androidzie Google) może przetwarzać mowę na swoich serwerach, na własnych warunkach tej usługi. Tekst możesz sprawdzić i poprawić, zanim go użyjesz.

Jeden produkt z ilością („dwie bułki”) jest wyszukiwany w telefonie i nic z niego nie wychodzi. Gdy mówisz kilka produktów naraz, aplikacja wysyła szyfrowanym połączeniem na nasz serwer **tylko tekst** tego, co mówisz, i język, w którym mówisz, a serwer prosi model sztucznej inteligencji o znalezienie produktów i oszacowanie ilości. Tak jak przy zdjęciu, nie wysyłamy imienia, profilu, wagi ani innych danych o tobie. Tekst nie jest przechowywany na naszym serwerze i nie służy do trenowania modeli AI.

- Model AI do tekstu to **Claude** firmy **Anthropic** (Anthropic PBC, USA), używany przez płatne API, którego warunki nie pozwalają Anthropic wykorzystywać danych do trenowania modeli.
- By usługa była uczciwa, a jej koszty pod kontrolą, serwer liczy zdania (około 10 dziennie na użytkownika) pod opisanym wyżej anonimowym identyfikatorem. Przechowuje tylko ich liczbę, czas i koszt, nigdy tekst ani znalezione produkty.

### Etykiety z wartościami odżywczymi

Gdy aplikacja nie zna zeskanowanego produktu, możesz sfotografować jego tabelę wartości odżywczych. Aplikacja wysyła szyfrowanym połączeniem na nasz serwer **tylko to zdjęcie**, a serwer każe modelowi **Gemini** Google (jak wyżej) przepisać wydrukowane wartości, które aplikacja wypełnia do sprawdzenia przed zapisaniem. Po odczytaniu zdjęcie jest usuwane; nie jest przechowywane i nie służy do trenowania modeli AI. By koszty były pod kontrolą, serwer liczy odczyty (około 10 dziennie na użytkownika) pod anonimowym identyfikatorem i przechowuje tylko ich liczbę, czas i koszt. Zdjęcia etykiet podlegają tej samej zgodzie i temu samemu przełącznikowi **Analiza AI** co zdjęcia posiłków.

### Skanowanie kodów kreskowych

Gdy skanujesz kod kreskowy pakowanej żywności, aplikacja wysyła **tylko kod** bezpośrednio do **Open Food Facts** (organizacja non-profit we Francji), które zwraca wartości odżywcze produktu. Jak każda strona internetowa Open Food Facts widzi adres IP twojego telefonu. Produkty, które już skanowano, oraz produkty z pakietów produktów w telefonie (niżej) są najpierw wyszukiwane w telefonie, więc ich kod w ogóle nie jest wysyłany.

### Pakiety produktów

Aby produkty w opakowaniach znajdowały się w wyszukiwaniu i po kodzie kreskowym szybko i bez połączenia, aplikacja przy pierwszym uruchomieniu pobiera z naszego serwera (Supabase, UE) **pakiet produktów** twojego kraju (produkty w opakowaniach z Open Food Facts, które się tam sprzedaje), a potem sprawdza jego cotygodniową aktualizację. W **Ustawieniach → Dane i prywatność → Pakiety produktów** możesz dodawać lub usuwać kraje, a po dniu w innym kraju aplikacja może zaproponować pakiet tego kraju. Pobranie nic o tobie nie wysyła: wszyscy dostają te same publiczne pliki. Jak każdy serwer internetowy nasz serwer widzi adres IP twojego telefonu i to, pakiet którego kraju jest pobierany, i przechowuje je tylko krótko w swoich logach technicznych. To, który kraj jest twoim krajem domowym, ustala się w telefonie (na podstawie karty SIM, strefy czasowej i regionu telefonu) i nie jest wysyłane.

### Subskrypcja Premium

Premium kupuje się przez **Google Play**, które obsługuje płatność. Nigdy nie widzimy danych twojej karty. Do sprawdzania, czy subskrypcja jest aktywna, używamy usługi **RevenueCat** (RevenueCat Inc., USA). RevenueCat otrzymuje anonimowy identyfikator i informacje o zakupie z Google Play (produkt, data, stan subskrypcji), ale nie twoje imię ani dane o zdrowiu.

### Raporty o błędach

Gdy aplikacja się zawiesi lub natrafi na błąd, wysyła raport techniczny do **Sentry** (Functional Software Inc.), przechowywany w UE. Raport zawiera wersję aplikacji, model telefonu i wersję systemu, ekran i miejsce w kodzie, gdzie wystąpił błąd, oraz anonimowy identyfikator instalacji, dzięki któremu wiadomo, ilu użytkowników dotyczy awaria. **Nigdy nie zawiera** twoich posiłków, nazw produktów, wagi, profilu, zdjęć, tego, co wpisujesz lub wyszukujesz, ani twojego adresu IP. Raporty są wysyłane tylko wtedy, gdy na to zezwolisz: aplikacja pyta raz, na końcu konfiguracji. Możesz to zmienić w każdej chwili w **Ustawieniach → Wysyłaj raporty o błędach**.

### Gdy do nas piszesz

Jeśli użyjesz **Napisz do nas**, otworzy się twoja aplikacja poczty. E-mail, który dostajemy, zawiera twój adres, twoją wiadomość i to, co aplikacja dopisuje na końcu: wersję aplikacji, system i język aplikacji. Używamy go tylko do odpowiedzi i usuwamy po załatwieniu sprawy, najpóźniej po 2 latach.

### Zgłoszenia problemów

Jeśli użyjesz **Ustawienia → Zgłoś problem**, aplikacja wysyła szyfrowanym połączeniem na nasz serwer (Supabase, UE) to, co formularz pokazuje, zanim stukniesz Wyślij: rodzaj problemu, twój tekst, zrzut ekranu, jeśli go wybierzesz (wcześniej zmniejszony), oraz dane techniczne wypisane pod formularzem (wersję i kompilację aplikacji, aktualizację aplikacji, system i jego wersję, model telefonu, język aplikacji i ekran, z którego przychodzisz). Zgłoszenie idzie z anonimowym identyfikatorem, a identyfikator urządzenia służy do liczenia zgłoszeń na urządzenie, tak jak przy zdjęciach. Nic więcej z telefonu nie jest dodawane: żadne posiłki, waga ani profil, chyba że je wpiszesz lub pokażesz na zrzucie ekranu, więc pomiń, proszę, dane osobowe, którymi nie chcesz się dzielić. Bez połączenia zgłoszenie czeka w telefonie i jest wysyłane przy następnym otwarciu aplikacji. Zgłoszenia czyta tylko twórca, by znajdować i naprawiać problemy oraz brakujące produkty; nigdy nie są publiczne, nie trafiają do Sentry i nie służą do trenowania modeli AI. Dziennie można wysłać około 5 zgłoszeń.

### Wyszukiwania, które nic nie znajdują

Gdy na ekranie Dodaj posiłek szukasz produktu i wychodzisz, nie wybierając żadnego, aplikacja zapamiętuje, co wpisano, byśmy wiedzieli, jakich produktów ludziom brakuje. Raz dziennie wysyła te wyszukiwania na nasz serwer (Supabase, UE), najwyżej 50 dziennie: każde z informacją, czy nic nie znalazło, czy znalazło produkty, których nie wybrano, z językiem aplikacji, krajem według regionu telefonu i dniem. Wyszukiwanie jest najpierw zamieniane na małe litery bez znaków diakrytycznych, a wyszukiwania krótsze niż 3 lub dłuższe niż 40 znaków, złożone tylko z cyfr albo podobne do adresu e-mail lub numeru telefonu nigdy nie są zapisywane. Serwer przechowuje tylko, **ile razy** dane wyszukiwanie pojawiło się w danym języku, kraju i dniu, nigdy kto je wpisał: żadnego identyfikatora użytkownika, identyfikatora urządzenia ani godziny. Żądanie używa anonimowego identyfikatora i identyfikatora urządzenia tylko do sprawdzenia dziennego limitu i nie są one zapisywane razem z wyszukiwaniami. Dzieje się to tylko wtedy, gdy na to zezwolisz, kiedy aplikacja zapyta na końcu konfiguracji. Bez połączenia wyszukiwania czekają w telefonie najwyżej tydzień. Możesz to wyłączyć w **Ustawieniach → Dane i prywatność → Pomagaj ulepszać listę jedzenia**; niewysłane jeszcze wyszukiwania są wtedy usuwane.

### Statystyki użycia

Abyśmy widzieli, gdzie ludzie przestają korzystać z aplikacji, liczy ona kilka kroków swojego użycia: pierwsze uruchomienie, ukończenie konfiguracji, pierwszy posiłek, pierwszy posiłek ze zdjęcia, pierwszy posiłek powiedziany na głos, otwarcie ekranu Premium, rozpoczęcie darmowego okresu próbnego i każdy dzień, w którym otwierasz aplikację, z liczbą dni od pierwszego uruchomienia (dokładnie do 60 dni, potem tygodniami do roku). Raz dziennie wysyła kroki z poprzednich dni na nasz serwer (Supabase, UE), każdy z tygodniem pierwszego uruchomienia (np. 2026-W51), wersją aplikacji, językiem aplikacji i krajem według regionu telefonu. Nic więcej nie jest liczone: żadne ekrany, stuknięcia, pory dnia, posiłki, wartości ani wyszukiwania. Serwer przechowuje tylko, **ile** było poszczególnych kroków w danym tygodniu pierwszego uruchomienia, liczbie dni, wersji, języku, kraju i dniu dostarczenia, nigdy kto je wysłał: żadnego identyfikatora użytkownika, identyfikatora urządzenia ani dokładnej godziny. Żądanie używa anonimowego identyfikatora i identyfikatora urządzenia tylko do sprawdzenia dziennego limitu i nie są one zapisywane razem z liczbami. Dzieje się to tylko wtedy, gdy na to zezwolisz, kiedy aplikacja zapyta na końcu konfiguracji. Bez połączenia kroki czekają w telefonie. Możesz to wyłączyć w **Ustawieniach → Dane i prywatność → Wysyłaj anonimowe statystyki użycia**; niewysłane jeszcze kroki są wtedy usuwane.

### Ta strona internetowa

Ta strona (miska.ramoo.cz) nie używa plików cookie ani czcionek z innych stron. Działa na **GitHub Pages** (GitHub Inc., USA), które jak każdy serwer internetowy przetwarza twój adres IP, by dostarczyć strony i utrzymać bezpieczeństwo usługi.

Aby wiedzieć, ile osób odwiedza stronę, używamy **Cloudflare Web Analytics** (Cloudflare Inc., USA). Mały skrypt Cloudflare wysyła do tej usługi adres strony, stronę, z której do nas trafiasz, rodzaj przeglądarki, systemu i urządzenia oraz to, jak szybko strona się wczytała. Nie zapisuje niczego w twojej przeglądarce i nie śledzi cię na innych stronach. Jak każdy serwer internetowy Cloudflare widzi przy tym twój adres IP, ale nie używa go, by cię rozpoznać. My widzimy tylko sumy, na przykład liczbę odwiedzin według strony, kraju i rodzaju urządzenia. Aplikacja nie używa tej usługi.

Nasze linki do Google Play mówią, że trafiasz tam z tej strony i z której wersji językowej, by Google Play mogło nam pokazać, ile osób stąd przyszło. Nie mówią nic o tobie.

## Dlaczego możemy przetwarzać dane (podstawa prawna)

- Udostępnianie aplikacji i jej funkcji, w tym analizy zdjęć, posiłków mówionych na głos i Premium: umowa z tobą (art. 6 ust. 1 lit. b RODO).
- Zdjęcia posiłków, tekst posiłków mówionych na głos i wyniki analizy mogą ujawniać informacje o zdrowiu. Analizujemy je więc tylko za twoją **wyraźną zgodą** (art. 9 ust. 2 lit. a), którą wyrażasz w aplikacji raz, przed analizą pierwszego zdjęcia lub pierwszego posiłku powiedzianego na głos. Możesz ją w każdej chwili wycofać przełącznikiem **Analiza AI** w Ustawieniach → Dane i prywatność albo przez Usuń moje dane.
- Zgłoszenia problemów: nasz prawnie uzasadniony interes w naprawie aplikacji, o której piszesz (art. 6 ust. 1 lit. f). Jeśli to, co piszesz lub pokazujesz, ujawnia informacje o zdrowiu, wysyłasz to za **wyraźną zgodą** (art. 9 ust. 2 lit. a), wyrażoną stuknięciem Wyślij; możesz ją wycofać przez Usuń moje dane albo pisząc do nas.
- Raporty o błędach, wyszukiwania, które nic nie znajdują, i statystyki użycia: twoja **zgoda** (art. 6 ust. 1 lit. a), wyrażona przyciskiem Zezwól, gdy aplikacja zapyta na końcu konfiguracji, jak wymagają tego zasady przechowywania i odczytywania informacji w telefonie (dyrektywa ePrivacy). Dopóki na to nie zezwolisz, nic z tego nie jest zapisywane ani wysyłane; zgodę możesz w każdej chwili wycofać trzema przełącznikami w Ustawieniach → Dane i prywatność. Zapisane liczby nie są powiązane z tobą.
- Limity przeciw nadużyciom i weryfikacja aplikacji: nasz prawnie uzasadniony interes w tym, by aplikacja działała, a jej koszty były pod kontrolą (art. 6 ust. 1 lit. f).
- Odwiedziny tej strony: nasz prawnie uzasadniony interes w tym, by wiedzieć, czy ludzie ją znajdują i co na niej czytają (art. 6 ust. 1 lit. f). Możesz wnieść sprzeciw, pisząc do nas, albo zablokować skrypt w przeglądarce; strona działa też bez niego.

## Jak długo przechowujemy dane

- Tekst posiłku powiedzianego na głos: na naszym serwerze tylko podczas odczytu; nie jest przechowywany.
- Zdjęcia: na naszym serwerze tylko na czas analizy; kopia zostaje przy posiłku w telefonie przez 7 dni, a mała miniatura do usunięcia posiłku.
- Dzienne liczby analiz (ile zdjęć, posiłków mówionych na głos i zdjęć etykiet wysłano danego dnia): 7 dni.
- Zapisy analiz i anonimowy identyfikator: do użycia **Usuń moje dane** albo przez 12 miesięcy od ostatniego użycia aplikacji; potem usuwamy je automatycznie, razem z zapisem w RevenueCat.
- Liczba wykorzystanych darmowych zdjęć w twoim telefonie (przechowywana tylko jako skrót z kluczem identyfikatora urządzenia): 12 miesięcy od ostatniego zdjęcia, także po Usuń moje dane, by usunięcie danych nie odnawiało darmowych zdjęć.
- Liczba zdjęć odrzuconych przez dostawcę AI jako szkodliwe i wynikające z niej wstrzymanie zdjęć (przechowywane jako skrót z kluczem identyfikatora urządzenia, nigdy samo zdjęcie): 30 dni od ostatniego takiego zdjęcia, także po Usuń moje dane. Przechowujemy ją, by chronić usługę przed nadużyciami.
- Raporty o błędach: najwyżej 90 dni w Sentry.
- Pobrania pakietów produktów: tylko krótko w logach technicznych serwera.
- Zgłoszenia problemów: do 180 dni od ich zamknięcia (naprawione, to nie błąd lub już wiemy) albo do użycia **Usuń moje dane**; zrzut ekranu jest usuwany od razu przy zamknięciu zgłoszenia. Dzienna liczba zgłoszeń: 7 dni.
- Liczby wyszukiwań, które nic nie znalazły: 12 miesięcy; nie są powiązane z nikim, więc Usuń moje dane nie może ich znaleźć. Dzienna liczba wysyłek: 7 dni.
- Statystyki użycia: 24 miesiące; nie są powiązane z nikim, więc Usuń moje dane nie może ich znaleźć. Dzienna liczba wysyłek: 7 dni.
- E-maile do wsparcia: do załatwienia sprawy, najwyżej 2 lata.
- Dane w telefonie: dopóki ich nie usuniesz, nie odinstalujesz aplikacji albo nie użyjesz Usuń moje dane.
- Odwiedziny tej strony: sumy widzimy w Cloudflare za ostatnie sześć miesięcy.

## Usuwanie danych

**Ustawienia → Usuń moje dane** usuwa wszystkie dane w telefonie oraz anonimowego użytkownika z jego zapisami i zgłoszeniami problemów na naszym serwerze, razem z zapisem w RevenueCat. Zostaje tylko liczba wykorzystanych darmowych zdjęć w twoim telefonie (jako skrót z kluczem, przez 12 miesięcy od ostatniego zdjęcia), by usunięcie danych nie odnawiało darmowych zdjęć, oraz ewentualna liczba zdjęć odrzuconych jako szkodliwe, przez 30 dni. Aktywną subskrypcję trzeba anulować w Google Play, o czym aplikacja przypomni. Pliki kopii zapasowej, które zapisano samodzielnie, zostają, więc usuń je samodzielnie.

## Przekazywanie poza UE

Niektórzy dostawcy (Anthropic, RevenueCat, Cloudflare oraz spółki matki Google, Supabase i Sentry) mają siedzibę w USA. Przekazywanie opiera się na ramach ochrony danych UE–USA (Data Privacy Framework) albo na standardowych klauzulach umownych Komisji Europejskiej. Wszyscy ci dostawcy przetwarzają dane tylko według naszych poleceń, na podstawie umowy powierzenia przetwarzania.

## Twoje prawa

Masz prawo dostępu do swoich danych, ich sprostowania lub usunięcia, ograniczenia przetwarzania, przenoszenia danych, sprzeciwu wobec przetwarzania na podstawie prawnie uzasadnionego interesu oraz prawo do wycofania zgody w każdej chwili. Ponieważ aplikacja nie ma konta, zwykle możemy cię rozpoznać tylko po anonimowym identyfikatorze w aplikacji. Większość praw wykonasz więc bezpośrednio w aplikacji (Usuń moje dane, przełącznik raportów o błędach). W każdej innej sprawie napisz na [support@ramoo.cz](mailto:support@ramoo.cz).

Możesz też złożyć skargę do organu nadzorczego: w Polsce do Prezesa Urzędu Ochrony Danych Osobowych (www.uodo.gov.pl) albo w Czechach do Urzędu Ochrony Danych Osobowych (Úřad pro ochranu osobních údajů, www.uoou.gov.cz), który nadzoruje nas.

## Dzieci

Aplikacja jest przeznaczona dla osób w wieku od 18 lat.

## Zmiany

Jeśli ta polityka się zmieni, opublikujemy nową wersję pod tym adresem z nową datą. O ważnych zmianach powiadomimy cię w aplikacji.
