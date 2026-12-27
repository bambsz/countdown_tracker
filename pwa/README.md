# 4 maja 2027 — PWA

Niezależna wersja webowa licznika. Nie wymaga Pythona, serwera aplikacyjnego ani kompilacji.

## Testy

```bash
node --test pwa/countdown.test.cjs
```

## Podgląd lokalny

```bash
python -m http.server 8080 --directory pwa
```

Otwórz http://localhost:8080. Produkcyjny hosting musi mieć HTTPS,
aby przeglądarka mogła zarejestrować service worker. Przed instalacją na
iPhonie otwórz stronę online w Safari, z menu Udostępnij wybierz Dodaj do
ekranu początkowego i uruchom ją z ikony. Po pobraniu zasobów licznik
działa offline. Ograniczenia przeglądarki/hostingu mogą wpływać na
dostępność cache. Przy zmianie zasobów należy zwiększyć nazwę CACHE w sw.js.

Dni robocze: poniedziałek–piątek bez polskich świąt ustawowych 2026–2027;
bieżący dzień jest liczony, 4 maja 2027 nie. Nie uwzględnia indywidualnych
urlopów ani dodatkowych dni wolnych od pracodawcy.
