# 4 maja 2027

Minimalna aplikacja Kivy na Androida. Wyświetla wyłącznie datę docelową
i trzy kafelki: dni, pełne tygodnie (z resztą dni) i dni robocze.

- Działa offline, nie potrzebuje dostępu do Internetu ani danych użytkownika.
- Aktualizuje licznik przy uruchomieniu, wznowieniu i co 30 sekund.
- Uwzględnia lokalną datę systemową.
- Dni liczone są od bieżącej daty włącznie do 4 maja 2027 wyłącznie.
- Dni robocze: poniedziałek–piątek bez polskich świąt ustawowych
  (kalendarz 2026–2027). Nie odejmuje indywidualnych urlopów ani
  dodatkowych dni wolnych wyznaczanych przez pracodawcę.
- W dniu docelowym i później wszystkie liczniki pokazują 0.

## Uruchomienie na Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

## WSL / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Testy (bez Kivy)

```bash
python -m unittest discover -s tests -v
```

Alternatywnie: `python -m pip install pytest` oraz `python -m pytest -q`.

## Android — GitHub Actions

1. Utwórz nowe repozytorium i prześlij wszystkie pliki (w tym ukryty katalog
   `.github`). Nie umieszczaj projektu w repozytorium Wind Tracker.
2. Przejdź do Actions → Build Android APK → Run workflow (albo wypchnij na main).
3. Po pomyślnym wykonaniu pobierz artefakt `countdown-may2027-debug-*`.
4. Rozpakuj archiwum i zainstaluj plik APK na telefonie ARM64.

Workflow testuje kod i buduje testowy APK podpisany kluczem debug.
Nie wymaga własnych kluczy ani GitHub Secrets. Klucz debug generowany na
runnerze może zmienić się między buildami; w takim wypadku aktualizacja
wymaga odinstalowania poprzedniej wersji. Nie ma danych do utraty.

Toolchain oparto na konfiguracji Wind Tracker:
Android API 36, NDK 28c, przypięty p4a i Buildozer,
jawnie instalowane stabilne build-tools (aidl), ograniczenie wersji
charset-normalizer. Sam build tego projektu wymaga weryfikacji na CI.

## Lokalny build APK

Buildozer wymaga Linux/WSL oraz zainstalowanego SDK/NDK i zależności
systemowych (patrz workflow). Następnie:

```bash
buildozer -v android debug
```

APK powstaje w `bin/`. Nie jest to build publikacyjny Google Play.
