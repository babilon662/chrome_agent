# Testowe

Chrome Extension - wygenerowane przez Chrome Agent

## 📁 Struktura Projektu

```
testowe/
├── manifest.json       # Konfiguracja rozszerzenia
├── background.js       # Service worker (logika w tle)
├── content.js          # Content script (interakcja ze stronami)
├── popup.html          # Interface popup
├── popup.js            # Logika popup
├── popup.css           # Style popup
├── icons/              # Ikony rozszerzenia
│   ├── icon16.png     (TODO: dodaj)
│   ├── icon48.png     (TODO: dodaj)
│   └── icon128.png    (TODO: dodaj)
└── README.md          # Ta dokumentacja

```

## 🚀 Jak Użyć

### 1. Dodaj Ikony
Utwórz ikony w rozmiarach:
- 16x16 px → `icons/icon16.png`
- 48x48 px → `icons/icon48.png`
- 128x128 px → `icons/icon128.png`

### 2. Załaduj Rozszerzenie w Chrome
1. Otwórz Chrome i przejdź do `chrome://extensions/`
2. Włącz "Tryb dewelopera" (Developer mode)
3. Kliknij "Załaduj rozpakowane" (Load unpacked)
4. Wybierz katalog tego projektu

### 3. Testuj i Rozwijaj
- Modyfikuj pliki zgodnie z potrzebami
- Po zmianach kliknij "Odśwież" na stronie rozszerzeń
- Używaj Chrome DevTools do debugowania

## 📝 Pliki Projektu

### manifest.json
Główny plik konfiguracyjny rozszerzenia (Manifest V3).

### background.js
Service worker - obsługuje eventy i logikę w tle.
- Uruchamia się gdy potrzebny
- Używaj `chrome.storage` do przechowywania danych
- Idealny do nasłuchiwania zdarzeń przeglądarki

### content.js
Content script - działa w kontekście stron WWW.
- Może modyfikować DOM strony
- Komunikuje się z background.js
- Działa w izolowanym środowisku

### popup.html/js/css
Interface rozszerzenia po kliknięciu ikony.
- Może używać większości Chrome APIs
- Zamyka się po utracie focusa
- Używaj `chrome.storage` do zapisywania ustawień

## 🔧 Dostosowanie

### Dodaj Nowe Uprawnienia
W `manifest.json` dodaj do sekcji `permissions`:
```json
"permissions": [
  "storage",
  "activeTab",
  "tabs",
  "notifications"
]
```

### Dodaj Nowe Content Scripts
W `manifest.json` dodaj do sekcji `content_scripts`:
```json
{
  "matches": ["https://example.com/*"],
  "js": ["content.js"]
}
```

### Dodaj Context Menu
W `background.js` użyj `chrome.contextMenus.create()`.

## 📚 Przydatne Linki

- [Chrome Extensions Documentation](https://developer.chrome.com/docs/extensions/)
- [Manifest V3 Guide](https://developer.chrome.com/docs/extensions/mv3/intro/)
- [Chrome APIs Reference](https://developer.chrome.com/docs/extensions/reference/)

## 🐛 Debugowanie

- **Popup**: Kliknij prawym na ikonę → Inspect popup
- **Background**: chrome://extensions/ → Inspect views: service worker
- **Content Script**: DevTools strony (F12) → Console

## 📦 Publikacja

Gdy rozszerzenie jest gotowe:
1. Spakuj katalog do ZIP
2. Przejdź do [Chrome Web Store Developer Dashboard](https://chrome.google.com/webstore/devconsole)
3. Zapłać jednorazową opłatę ($5)
4. Wypełnij szczegóły i prześlij ZIP

---

Wygenerowane przez **Chrome Agent** 🤖
