---
layout: default
lang: en
title: Privacy policy
description: What data Miska handles, where it goes and what rights you have.
permalink: /privacy/
alternate: /cs/soukromi/
alternate_sk: /sk/sukromie/
alternate_pl: /pl/prywatnosc/
alternate_de: /de/datenschutz/
---

# Privacy policy

<p class="meta">Miska · Last updated: 2 January 2027</p>

Miska is an app for keeping track of what you eat. This policy says what data the app handles, where the data goes and what rights you have. In short: your meals, weight and profile stay on your phone. Only the things needed for a feature leave the phone: a meal photo you want analysed, the text of a meal you say aloud, a scanned barcode, a problem report you send, and technical crash reports and anonymous usage counts, which you can turn off. We show no ads and we do not sell data.

## Who is responsible

The controller of your personal data is Ing. Ivan Procházka, Czech Republic, IČO 05190657 (the "developer", "we"). Contact for anything about privacy: [support@ramoo.cz](mailto:support@ramoo.cz).

## Data that stays on your phone

Everything you enter is stored only in the app on your phone. That includes your profile (sex for the calculation, year of birth, height, weight, activity, goal and daily target), your meals and their notes, your weight entries and your settings. We have no access to this data, and there is no account in this version of the app.

- **Android backup.** If backup is turned on in your phone's settings, Android may back up the app's data to your Google account, as it does for other apps. Google runs and encrypts this backup, and you can turn it off in the phone's settings.
- **Backup file.** If you save a backup file in Settings, it holds all your data and is not encrypted. Where you keep or send it is up to you.
- **Photos.** Photos are not stored in your gallery. The copy the app makes for the analysis is deleted from the phone once you check the result; a copy for looking at the photo (about 1024 pixels) stays with the meal on the phone for 7 days, and a small thumbnail (about 200 × 200 pixels) stays after that and goes when the meal is deleted. These copies are not part of backups.

## Data that leaves your phone

### Meal photo analysis

When you take or pick a photo for analysis, the app shrinks it (longer side at most 1,024 px) and sends it over an encrypted connection to our server, which asks an AI model to recognise the food and estimate the portions. We send **only the photo**, with no name, profile, weight or other data about you. The photo is deleted once the analysis is done. It is not stored on the server and it is not used to train AI models.

- Our server runs at **Supabase** (Supabase Inc.), in a data centre in the EU.
- The AI model is **Gemini** from **Google** (Google Ireland Ltd.), used through its paid API, whose terms do not allow Google to use the data to train its models.
- **When Gemini is not available** (for example during an outage), the photo goes to **Claude** from **Anthropic** (Anthropic PBC, USA) instead, only if you agreed to this in the app. It is used through its paid API too, whose terms do not allow Anthropic to use the data to train its models.

To count the photo analyses (5 free analyses per device, unlimited with Premium) and to protect the service from abuse, the app also needs the following:

- **An anonymous user ID.** On first use, our server creates a random identifier. It is not linked to your name or email.
- **A device identifier.** The app sends the Android ID, which identifies this app on your phone. The server never stores it in readable form, only a one-way keyed hash, so the 5 free photos cannot be renewed simply by clearing the app's data. It is not the advertising ID.
- **An app check.** Google Play Integrity confirms that the request comes from our real app on a real phone.

The server keeps only the number and date of analyses, their cost and the anonymous user ID. It keeps no photos and no results.

### Spoken meals

When you tap **Speak** on Add meal, the phone's own speech recognition turns what you say into text. The app never records or sends audio. It asks for recognition on the phone itself where the phone supports it; otherwise the phone's speech service (Google on Android) may process the speech on its servers, under Google's own terms for that service. You can check and correct the text before you use it.

A single food with an amount ("two rolls") is looked up on the phone, and nothing leaves it. When you say several foods at once, the app sends **only the text** of what you said and the language you spoke in over an encrypted connection to our server, which asks an AI model to find the foods and estimate the amounts. Like a photo, it goes with no name, profile, weight or other data about you. The text is not stored on our server and it is not used to train AI models.

- The AI model for the text is **Claude** from **Anthropic** (Anthropic PBC, USA), used through its paid API, whose terms do not allow Anthropic to use the data to train its models.
- To keep the service fair and its costs under control, the server counts the sentences (about 10 a day per user) with the anonymous user ID described above. It keeps only the number and time of the sentences and their cost, never the text or the foods found.

### Nutrition labels

When the app does not know a scanned product, you can photograph its nutrition table. The app sends **only that photo** over an encrypted connection to our server, which has Google's **Gemini** model (as above) copy the printed values, and fills them in for you to check before you save. The photo is deleted once it is read; it is not stored and not used to train AI models. To keep costs under control, the server counts the reads (about 10 a day per user) with the anonymous user ID, keeping only their number, time and cost. Label photos fall under the same consent and the same **AI analysis** switch as meal photos.

### Barcode scanning

When you scan the barcode of a packaged food, the app sends **only the code** directly to **Open Food Facts** (a non-profit association in France), which returns the product's nutrition values. Like any website, Open Food Facts sees your phone's IP address. Products you have already scanned, and the products of the product packs on your phone (below), are looked up on the phone first, so their codes are not sent at all.

### Product packs

So that packaged products are found in the search and by barcode quickly and without a connection, the app downloads a **product pack** of your country (the packaged products of Open Food Facts sold there) from our server (Supabase, EU) when it first starts, and then looks for the pack's weekly update. In **Settings → Data and privacy → Product packs** you can add or remove countries, and after a day in another country the app may offer you that country's pack. A download sends nothing about you: everyone gets the same public files. Like any web server, our server sees your phone's IP address and which country's pack is downloaded, and keeps them only in its technical logs for a short time. Which country is your home is worked out on the phone (from the SIM, the time zone and the phone's region) and is not sent.

### Premium subscription

Premium is bought through **Google Play**, which handles the payment. We never see your card details. To check whether a subscription is active, we use **RevenueCat** (RevenueCat Inc., USA). RevenueCat receives the anonymous user ID and the purchase information from Google Play (product, date, state of the subscription), but not your name and not your health data.

### Crash reports

If the app crashes or hits an error, it sends a technical report to **Sentry** (Functional Software Inc.), stored in the EU. The report contains the app version, the phone model and system version, the screen and the place in the code where the error happened, and an anonymous install ID used to count how many users a crash affects. It **never contains** your meals, food names, weight, profile, photos, what you typed or searched for, or your IP address. Crash reports are sent only if you allow them: the app asks once, at the end of the setup. You can change it any time in **Settings → Send crash reports**.

### When you write to us

If you use **Write to us**, your email app opens. The email we receive contains your address, your message and what the app adds at the end: the app version, the system and the app language. We use it only to answer you, and we delete it when the matter is settled, at the latest after 2 years.

### Problem reports

If you use **Settings → Report a problem**, the app sends over an encrypted connection to our server (Supabase, EU) what the form shows before you tap Send: the kind of problem, your text, the screenshot if you picked one (made smaller first), and the technical details listed under the form (app version and build, the app update, system and its version, phone model, app language and the screen you came from). It goes with the anonymous user ID, and the device identifier counts the reports per device, as for photos. Nothing else from the phone is added: no meals, weight or profile, unless you write them or show them in the screenshot, so please leave out personal details you don't want to share. Without a connection the report waits on the phone and is sent the next time you open the app. Only the developer reads reports, to find and fix problems and missing foods; they are never public and not sent to Sentry or used to train AI models. About 5 reports a day can be sent.

### Searches that find nothing

When you search for a food in Add meal and leave without picking one, the app keeps what you typed, so we learn which foods people miss. Once a day it sends these searches to our server (Supabase, EU), at most 50 a day: each with whether it found nothing or found foods you did not pick, the app language, the country of the phone's region and the day. A search is first changed to lower case without accents, and searches shorter than 3 or longer than 40 characters, made only of numbers, or looking like an email address or a phone number are never kept. The server stores only **how many times** each search was made per language, country and day, never who made it: no user ID, device identifier or time. The request uses the anonymous user ID and the device identifier only to check the daily limit, and they are not stored with the searches. This happens only if you allow it when the app asks at the end of the setup. Without a connection the searches wait on the phone for a week at most. You can turn this off in **Settings → Data and privacy → Help improve the food list**; the searches not sent yet are then deleted.

### Usage counts

So we can see where people stop using the app, it counts a few steps of its own use: the first start, finishing the setup, the first meal, the first meal from a photo, the first spoken meal, opening the Premium screen, starting the free trial, and each day you open the app, with the number of days since the first start (exactly up to 60 days, then by weeks up to a year). Once a day it sends the steps of the days before to our server (Supabase, EU), each with the week of the first start (e.g. 2026-W51), the app version, the app language and the country of the phone's region. Nothing else is counted: no screens, taps, times of day, meals, values or searches. The server stores only **how many** of each step there were per week of first start, days, version, language, country and the day they arrived, never who sent them: no user ID, device identifier or exact time. The request uses the anonymous user ID and the device identifier only to check the daily limit, and they are not stored with the counts. This happens only if you allow it when the app asks at the end of the setup. Without a connection the steps wait on the phone. You can turn this off in **Settings → Data and privacy → Share anonymous usage counts**; the steps not sent yet are then deleted.

### This website

This website (miska.ramoo.cz) uses no cookies and no fonts from other sites. It is hosted on **GitHub Pages** (GitHub Inc., USA), which, like any web server, processes your IP address to deliver the pages and keep the service secure.

To see how many people visit the website, we use **Cloudflare Web Analytics** (Cloudflare Inc., USA). A small script from Cloudflare sends it the address of the page, the page that brought you here, the kind of browser, system and device, and how fast the page loaded. It stores nothing in your browser and does not follow you to other sites. Like any web server, Cloudflare sees your IP address when it receives this, but does not use it to recognize you. We see only totals, such as the number of visits by page, country and kind of device. The app does not use this service.

Our links to Google Play say that you came from this website and from which language version, so that Google Play can show us how many people came from here. They say nothing about you.

## Why we may process the data (legal basis)

- Providing the app and its features, including photo analysis, spoken meals and Premium: the contract with you (GDPR Art. 6(1)(b)).
- Meal photos, the text of spoken meals and the analysis results may reveal health information. We analyse them only with your **explicit consent** (Art. 9(2)(a)), which you give in the app once, before the first photo or spoken meal is analysed, and which you can withdraw at any time with the **AI analysis** switch in Settings → Data and privacy, or with Delete my data.
- Problem reports: our legitimate interest in fixing the app you report about (Art. 6(1)(f)). If what you write or show reveals health information, you send it with your **explicit consent** (Art. 9(2)(a)), given by tapping Send; you can withdraw it with Delete my data or by writing to us.
- Crash reports, searches that find nothing and usage counts: your **consent** (Art. 6(1)(a)), given with Allow when the app asks at the end of the setup, as the rules on storing and reading information on your phone require (the ePrivacy Directive, in Czechia § 89(3) of the Electronic Communications Act). Until you allow them nothing of this is kept or sent; you can withdraw the consent any time with the three switches in Settings → Data and privacy. The stored counts are not linked to you.
- Limits against abuse and the app check: our legitimate interest in keeping the app working and its costs under control (Art. 6(1)(f)).
- Visits of this website: our legitimate interest in knowing whether people find it and what they read (Art. 6(1)(f)). You can object by writing to us, or block the script in your browser; the website works without it.

## How long we keep data

- The text of a spoken meal: on our server only while it is read; it is not stored.
- Photos: on our server only for the duration of the analysis; a copy stays with the meal on your phone for 7 days, and a small thumbnail until the meal is deleted.
- Daily counts of analyses (how many photos, spoken meals and label photos you sent that day): 7 days.
- Records of analyses and the anonymous user ID: until you use **Delete my data**, or until 12 months pass without you using the app, when we delete them automatically, including the record at RevenueCat.
- The count of free photos used on your phone (stored only as the keyed hash of the device identifier): 12 months after the last photo, also after Delete my data, so deleting your data does not renew the free photos.
- The count of photos the AI provider refused as harmful, and a pause of photos it caused (stored as the keyed hash of the device identifier, never the photo): 30 days after the last such photo, also after Delete my data. We keep it to protect the service from abuse.
- Crash reports: at most 90 days in Sentry.
- Downloads of product packs: only in the server's technical logs, for a short time.
- Problem reports: until 180 days after we close them (fixed, not a bug or already known), or until you use **Delete my data**; a screenshot is deleted as soon as its report is closed. The daily count of reports: 7 days.
- Counts of searches that found nothing: 12 months; they are linked to no one, so Delete my data cannot find them. The daily count of sends: 7 days.
- Usage counts: 24 months; they are linked to no one, so Delete my data cannot find them. The daily count of sends: 7 days.
- Emails to support: until the matter is settled, at most 2 years.
- Data on the phone: until you delete it, delete the app or use Delete my data.
- Visits of this website: we can see the totals for the past six months in Cloudflare.

## Deleting your data

**Settings → Delete my data** deletes all data on the phone and the anonymous user with its records and problem reports on our server, including the record at RevenueCat. Only the count of free photos used on your phone stays (as the keyed hash, for 12 months after the last photo), so deleting your data does not renew the free photos, and any count of photos refused as harmful, for 30 days. An active subscription must be cancelled in Google Play, and the app says so. Backup files you saved yourself are not touched, so delete them yourself.

## Transfers outside the EU

Some providers (Anthropic, RevenueCat, Cloudflare, and the parent companies of Google, Supabase and Sentry) are based in the USA. Transfers rely on the EU–US Data Privacy Framework or the European Commission's standard contractual clauses. All of these providers process the data only on our instructions, under a data processing agreement.

## Your rights

You have the right to access your data, to have it corrected or deleted, to restrict its processing, to data portability, to object to processing based on legitimate interest, and to withdraw consent at any time. Because the app has no account, we can usually only identify you by the anonymous ID in the app. Most rights are therefore exercised directly in the app (Delete my data, the crash reports switch). For anything else, write to [support@ramoo.cz](mailto:support@ramoo.cz).

You can also lodge a complaint with the supervisory authority, the Office for Personal Data Protection (Úřad pro ochranu osobních údajů, www.uoou.gov.cz).

## Children

The app is intended for people aged 18 and over.

## Changes

If this policy changes, we will publish the new version at this address with a new date. We will tell you about important changes in the app.
