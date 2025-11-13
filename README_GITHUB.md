# Chrome Agent - AI Assistant for Chrome Extension Development

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

🤖 Inteligentny agent AI specjalizujący się w projektowaniu i tworzeniu wtyczek do Google Chrome. System zapewnia kompleksową pomoc w każdym aspekcie rozwoju rozszerzeń Chrome - od architektury po publikację w Chrome Web Store.

## ✨ Główne Funkcje

- 🏗️ **Architektura Rozszerzeń** - Profesjonalne wzorce projektowe
- 📝 **Manifest V3** - Gotowe szablony i konfiguracje
- 🎨 **Generowanie Kodu** - Automatyczne tworzenie boilerplate
- 💡 **Best Practices** - Sprawdzone porady i wskazówki
- 🔒 **Bezpieczeństwo** - Wbudowane zabezpieczenia
- 🚀 **Publikacja** - Przewodnik po Chrome Web Store
- 🔧 **10 Obszarów Ekspertyzy** - Kompletne wsparcie rozwoju

## 🚀 Szybki Start

### Instalacja

```bash
# Sklonuj repozytorium
git clone https://github.com/twoj-username/chrome-agent.git
cd chrome-agent

# Opcjonalnie: utwórz wirtualne środowisko
python -m venv venv
source venv/bin/activate  # Linux/Mac
# lub
.\venv\Scripts\Activate.ps1  # Windows PowerShell

# Nie wymaga dodatkowych zależności! 
# Używa tylko standardowej biblioteki Python
```

### Użycie

#### 🎮 Metoda 1: Interaktywna Konsola (Najłatwiejsza!)

```bash
python interactive.py
```

Zadawaj pytania w czasie rzeczywistym i otrzymuj natychmiastowe odpowiedzi!

#### 🏗️ Metoda 2: Generowanie Kompletnego Projektu

```bash
python generate_project.py "Moje Super Rozszerzenie"
```

Automatycznie tworzy gotowy do użycia projekt rozszerzenia Chrome!

#### 📚 Metoda 3: W Kodzie Python

```python
from agent_manager import AgentManager
from agents import ChromeAgent

# Inicjalizacja
manager = AgentManager()
chrome_agent = ChromeAgent()
manager.register_agent(chrome_agent)

# Zadaj pytanie
response = chrome_agent.process_request("How do I create a popup?")
print(response['response'])

# Wygeneruj projekt
boilerplate = chrome_agent.generate_extension_boilerplate(
    extension_name="My Extension",
    include_content_script=True,
    include_popup=True,
    include_background=True
)
```

## 📚 Dostępne Skrypty

| Skrypt | Opis |
|--------|------|
| `interactive.py` | 🎮 Interaktywna konsola - rozmowa z agentem |
| `generate_project.py` | 🏗️ Generator projektów rozszerzeń |
| `how_to_use.py` | 📖 Szczegółowy przewodnik użycia |
| `quick_demo.py` | ⚡ Szybka demonstracja możliwości |
| `example_usage.py` | 📝 Pełne przykłady użycia API |

## 🎯 Możliwości Chrome Agent

### 1️⃣ Manifest V3 Configuration
Gotowe szablony manifestów dla różnych typów rozszerzeń:
- Basic - podstawowa konfiguracja
- Content Script - z obsługą content scripts
- Popup - z interfejsem popup
- Advanced - pełna konfiguracja

### 2️⃣ Content Scripts Development
- Przykłady kodu
- Best practices
- Komunikacja z background
- Manipulacja DOM

### 3️⃣ Background Service Workers
- Event-driven architecture
- Persistent storage
- Alarm scheduling
- Message passing

### 4️⃣ Popup & Options Pages
- Responsive UI
- State management
- Chrome API integration
- Modern frameworks support

### 5️⃣ Chrome API Integration
Wsparcie dla wszystkich popularnych APIs:
- `chrome.storage` - przechowywanie danych
- `chrome.tabs` - zarządzanie zakładkami
- `chrome.runtime` - lifecycle i messaging
- `chrome.action` - kontrola ikony
- `chrome.scripting` - iniekcja skryptów
- i wiele więcej...

### 6️⃣ Security Best Practices
- Content Security Policy
- Permission minimization
- Input validation
- Secure communication

### 7️⃣ Publishing Guidance
Krok po kroku przez proces publikacji w Chrome Web Store

## 📖 Przykłady Zapytań

```python
# Pytania o manifest
response = chrome_agent.process_request("How do I create a manifest?")

# Content scripts
response = chrome_agent.process_request("Tell me about content scripts")

# Popup interface
response = chrome_agent.process_request("How to create a popup?")

# Background workers
response = chrome_agent.process_request("Explain service workers")

# Architecture
response = chrome_agent.process_request("What's the best structure?")

# APIs
response = chrome_agent.process_request("What Chrome APIs are available?")

# Security
response = chrome_agent.process_request("Security best practices?")

# Publishing
response = chrome_agent.process_request("How to publish my extension?")
```

## 🏗️ Struktura Projektu

```
chrome-agent/
├── agent_manager.py         # System zarządzania agentami
├── agents/
│   ├── __init__.py          # Inicjalizacja pakietu
│   └── chrome_agent.py      # Chrome Extension Agent
├── interactive.py           # Interaktywna konsola
├── generate_project.py      # Generator projektów
├── how_to_use.py           # Przewodnik użycia
├── quick_demo.py           # Szybka demonstracja
├── example_usage.py        # Przykłady użycia
├── README.md               # Ta dokumentacja
├── LICENSE                 # Licencja MIT
└── .gitignore             # Git ignore
```

## 🎓 Dokumentacja

Pełna dokumentacja dostępna w [README.md](README.md)

## 🤝 Kontrybucje

Kontrybucje są mile widziane! 

1. Fork repozytorium
2. Utwórz branch (`git checkout -b feature/AmazingFeature`)
3. Commit zmian (`git commit -m 'Add some AmazingFeature'`)
4. Push do branch (`git push origin feature/AmazingFeature`)
5. Otwórz Pull Request

### Pomysły na rozwój:
- 🔧 Dodanie nowych agentów (Firefox, Edge extensions)
- 📊 Dashboard do zarządzania projektami
- 🧪 Automatyczne testowanie rozszerzeń
- 🌍 Wsparcie wielojęzyczne
- 🎨 GUI interface

## 📝 Wymagania

- Python 3.7 lub nowszy
- Brak dodatkowych zależności!

## 📄 Licencja

Ten projekt jest dostępny na licencji MIT - zobacz plik [LICENSE](LICENSE) dla szczegółów.

## 👨‍💻 Autor

Stworzony z ❤️ dla społeczności developerów Chrome Extensions

## 🔗 Przydatne Linki

- [Chrome Extensions Documentation](https://developer.chrome.com/docs/extensions/)
- [Manifest V3 Guide](https://developer.chrome.com/docs/extensions/mv3/intro/)
- [Chrome API Reference](https://developer.chrome.com/docs/extensions/reference/)
- [Chrome Web Store Dashboard](https://chrome.google.com/webstore/devconsole)

## 🆘 Wsparcie

Jeśli masz pytania lub problemy:

1. Sprawdź [Issues](https://github.com/twoj-username/chrome-agent/issues)
2. Utwórz nowe Issue
3. Uruchom `python how_to_use.py` dla szczegółowej pomocy

## 🌟 Star History

Jeśli projekt Ci się podoba, zostaw ⭐!

---

**Wersja:** 1.0.0  
**Status:** Active Development  
**Last Updated:** Listopad 2025
