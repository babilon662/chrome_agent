"""
Generator projektu Chrome Extension
Automatycznie tworzy kompletny projekt rozszerzenia.
"""

from agent_manager import AgentManager
from agents import ChromeAgent
import os
import sys


def create_project(extension_name, output_dir="output"):
    """Utwórz kompletny projekt rozszerzenia"""
    
    print(f"🚀 Generator Chrome Extension")
    print(f"="*70)
    print()
    
    # Inicjalizacja agenta
    print("1️⃣  Inicjalizacja Chrome Agent...")
    manager = AgentManager()
    chrome_agent = ChromeAgent()
    manager.register_agent(chrome_agent)
    print("   ✅ Agent gotowy\n")
    
    # Generowanie boilerplate
    print("2️⃣  Generowanie struktury projektu...")
    boilerplate = chrome_agent.generate_extension_boilerplate(
        extension_name=extension_name,
        include_content_script=True,
        include_popup=True,
        include_background=True
    )
    print(f"   ✅ Wygenerowano {len(boilerplate['files'])} plików\n")
    
    # Tworzenie katalogów
    print("3️⃣  Tworzenie struktury katalogów...")
    project_dir = os.path.join(output_dir, extension_name.lower().replace(" ", "-"))
    icons_dir = os.path.join(project_dir, "icons")
    
    os.makedirs(project_dir, exist_ok=True)
    os.makedirs(icons_dir, exist_ok=True)
    print(f"   ✅ Katalog: {project_dir}\n")
    
    # Zapisywanie plików
    print("4️⃣  Zapisywanie plików...")
    created_files = []
    for filename, content in boilerplate['files'].items():
        filepath = os.path.join(project_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        created_files.append(filepath)
        print(f"   ✅ {filename}")
    
    # Tworzenie README dla projektu
    print("\n5️⃣  Tworzenie dokumentacji...")
    readme_content = f"""# {extension_name}

Chrome Extension - wygenerowane przez Chrome Agent

## 📁 Struktura Projektu

```
{os.path.basename(project_dir)}/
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
{{
  "matches": ["https://example.com/*"],
  "js": ["content.js"]
}}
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
"""
    
    readme_path = os.path.join(project_dir, "README.md")
    with open(readme_path, 'w', encoding='utf-8') as f:
        f.write(readme_content)
    print(f"   ✅ README.md\n")
    
    # Tworzenie .gitignore
    gitignore_content = """# OS
.DS_Store
Thumbs.db

# IDE
.vscode/
.idea/
*.swp

# Node (jeśli używasz)
node_modules/
package-lock.json

# Build
dist/
*.zip

# Chrome
*.pem
"""
    gitignore_path = os.path.join(project_dir, ".gitignore")
    with open(gitignore_path, 'w', encoding='utf-8') as f:
        f.write(gitignore_content)
    print(f"   ✅ .gitignore\n")
    
    # Podsumowanie
    print("="*70)
    print("✅ PROJEKT UTWORZONY POMYŚLNIE!")
    print("="*70)
    print()
    print(f"📁 Lokalizacja: {os.path.abspath(project_dir)}")
    print(f"📄 Plików: {len(created_files) + 2}")  # +2 za README i .gitignore
    print()
    print("📝 Kolejne kroki:")
    for i, step in enumerate(boilerplate['instructions'], 1):
        print(f"   {i}. {step}")
    print()
    print("💡 Wskazówki:")
    print("   • Dodaj ikony w katalogu icons/")
    print("   • Przeczytaj README.md w projekcie")
    print("   • Otwórz chrome://extensions/ aby załadować rozszerzenie")
    print()
    
    return project_dir


def main():
    # Sprawdź argumenty
    if len(sys.argv) > 1:
        extension_name = " ".join(sys.argv[1:])
    else:
        print("🤖 Chrome Extension Generator")
        print()
        extension_name = input("Nazwa rozszerzenia: ").strip()
        
        if not extension_name:
            extension_name = "My Chrome Extension"
            print(f"   Używam domyślnej nazwy: {extension_name}")
    
    print()
    
    # Generuj projekt
    try:
        project_dir = create_project(extension_name)
        print(f"🎉 Sukces! Twój projekt jest gotowy w: {project_dir}")
    except Exception as e:
        print(f"❌ Błąd: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
