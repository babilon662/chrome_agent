# Chrome Extension Development Agent

System agentów specjalizujących się w różnych aspektach tworzenia oprogramowania. Obecnie zawiera **Chrome Agent** - eksperta w projektowaniu i tworzeniu wtyczek do Google Chrome.

## 🎯 Funkcjonalność

### Chrome Agent (`chrome_agent`)

Agent specjalizujący się w:

- ✅ Projektowaniu architektury rozszerzeń Chrome
- ✅ Konfiguracji Manifest V3
- ✅ Tworzeniu Content Scripts
- ✅ Implementacji Background Service Workers
- ✅ Projektowaniu Popup i Options Pages
- ✅ Integracji z Chrome API
- ✅ Bezpieczeństwie rozszerzeń
- ✅ Publikacji w Chrome Web Store
- ✅ Optymalizacji wydajności
- ✅ Kompatybilności międzyprzeglądarkowej

## 📁 Struktura Projektu

```
coding_agent/
├── agent_manager.py         # System zarządzania agentami
├── agents/
│   ├── __init__.py          # Inicjalizacja pakietu agents
│   └── chrome_agent.py      # Agent Chrome Extension
├── example_usage.py         # Przykłady użycia
└── README.md                # Dokumentacja
```

## 🚀 Instalacja

```powershell
# Sklonuj repozytorium
git clone <repository-url>
cd coding_agent

# Opcjonalnie: utwórz wirtualne środowisko
python -m venv venv
.\venv\Scripts\Activate.ps1

# Nie wymaga dodatkowych zależności - używa tylko standardowej biblioteki Python
```

## 💻 Podstawowe Użycie

### 1. Inicjalizacja Systemu Agentów

```python
from agent_manager import AgentManager
from agents import ChromeAgent

# Utwórz manager agentów
manager = AgentManager()

# Utwórz i zarejestruj Chrome Agent
chrome_agent = ChromeAgent()
manager.register_agent(chrome_agent)
```

### 2. Interakcja z Chrome Agent

```python
# Bezpośrednie użycie agenta
response = chrome_agent.process_request("How do I create a manifest.json?")
print(response)

# Lub przez manager
response = manager.route_request("chrome_agent", "Tell me about content scripts")
print(response)
```

### 3. Sprawdzenie Możliwości Agenta

```python
# Poznaj możliwości agenta
capabilities = chrome_agent.get_capabilities()
for capability in capabilities:
    print(f"• {capability}")
```

## 🎓 Przykłady Użycia

### Przykład 1: Uzyskanie Informacji o Manifest

```python
response = chrome_agent.process_request("How do I create a manifest?")
print(f"Topic: {response['topic']}")
print(f"Templates available: {list(response['templates'].keys())}")
```

### Przykład 2: Generowanie Boilerplate'u Rozszerzenia

```python
boilerplate = chrome_agent.generate_extension_boilerplate(
    extension_name="My Awesome Extension",
    include_content_script=True,
    include_popup=True,
    include_background=True
)

# Wyświetl wygenerowane pliki
for filename, content in boilerplate['files'].items():
    print(f"\n{'='*50}")
    print(f"File: {filename}")
    print(f"{'='*50}")
    print(content[:200] + "...")
```

### Przykład 3: Pytania o Content Scripts

```python
response = chrome_agent.process_request("Tell me about content scripts")
print(f"Response: {response['response']}")
print(f"\nBest Practices:")
for practice in response['best_practices']:
    print(f"  • {practice}")
print(f"\nExample Code:\n{response['example_code']}")
```

### Przykład 4: Informacje o Publikacji

```python
response = chrome_agent.process_request("How to publish my extension?")
print(f"Steps:")
for step in response['publishing_steps']:
    print(f"  {step}")
```

## 🔍 Typy Zapytań

Chrome Agent rozpoznaje i obsługuje następujące typy zapytań:

| Typ Zapytania | Przykład | Zwracane Informacje |
|---------------|----------|---------------------|
| **Manifest** | "How do I create a manifest?" | Szablony, best practices, dokumentacja |
| **Content Scripts** | "Tell me about content scripts" | Przykłady kodu, best practices, tips |
| **Popup** | "How to create a popup?" | Struktura HTML/JS/CSS, best practices |
| **Background** | "Explain service workers" | Przykłady, common APIs, best practices |
| **Architecture** | "What's the best structure?" | Struktura projektu, wzorce architektoniczne |
| **APIs** | "What Chrome APIs are available?" | Lista APIs, opisy, dokumentacja |
| **Security** | "Security best practices?" | Porady bezpieczeństwa, vulnerabilities |
| **Publishing** | "How to publish?" | Kroki publikacji, wymagania, tips |

## 🛠️ Uruchomienie Przykładów

Pełny skrypt demonstracyjny:

```powershell
python example_usage.py
```

Ten skrypt pokazuje:
- ✅ Inicjalizację systemu agentów
- ✅ Wszystkie typy zapytań
- ✅ Generowanie boilerplate'u
- ✅ Formatowanie odpowiedzi
- ✅ Interaktywne użycie

## 📚 API Reference

### AgentManager

```python
manager = AgentManager()
manager.register_agent(agent)           # Rejestracja agenta
manager.get_agent(name)                 # Pobranie agenta
manager.list_agents()                   # Lista wszystkich agentów
manager.route_request(name, request)    # Przekazanie zapytania
```

### ChromeAgent

```python
agent = ChromeAgent()
agent.introduce()                       # Przedstawienie agenta
agent.get_capabilities()                # Lista możliwości
agent.process_request(request)          # Przetworzenie zapytania
agent.generate_extension_boilerplate(   # Generowanie boilerplate'u
    extension_name="Name",
    include_content_script=True,
    include_popup=True,
    include_background=True
)
```

## 🎨 Szablony Manifest

Chrome Agent dostarcza gotowe szablony:

- **basic**: Podstawowa konfiguracja
- **content_script**: Z content scripts
- **popup**: Z popup interface
- **advanced**: Pełna konfiguracja (background, content scripts, permissions)

Przykład użycia:

```python
response = chrome_agent.process_request("Show me manifest templates")
templates = response['templates']
basic_manifest = templates['basic']
```

## 🔐 Bezpieczeństwo

Chrome Agent zawiera wbudowane porady bezpieczeństwa:

```python
response = chrome_agent.process_request("Security best practices")
for practice in response['best_practices']:
    print(practice)
```

## 📖 Dodatkowe Zasoby

Chrome Agent dostarcza linki do:

- [Chrome Extensions Documentation](https://developer.chrome.com/docs/extensions/)
- [Manifest V3 Guide](https://developer.chrome.com/docs/extensions/mv3/intro/)
- [Chrome API Reference](https://developer.chrome.com/docs/extensions/reference/)
- [Chrome Web Store Dashboard](https://chrome.google.com/webstore/devconsole)

## 🚧 Rozwój

### Dodawanie Nowych Agentów

Aby dodać nowego agenta:

1. Utwórz nową klasę dziedziczącą po `BaseAgent`
2. Zaimplementuj metody `process_request()` i `get_capabilities()`
3. Dodaj do `agents/__init__.py`
4. Zarejestruj w `AgentManager`

Przykład:

```python
from agent_manager import BaseAgent

class NewAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="new_agent", expertise="Your expertise")
        self.capabilities = ["Capability 1", "Capability 2"]
    
    def process_request(self, request: str) -> dict:
        # Implementacja
        return {"response": "..."}
    
    def get_capabilities(self) -> list:
        return self.capabilities
```

## 🤝 Wkład w Projekt

Chętnie przyjmujemy kontrybucje! Możesz pomóc przez:

- 🐛 Zgłaszanie bugów
- 💡 Proponowanie nowych funkcji
- 📝 Poprawianie dokumentacji
- 🔧 Dodawanie nowych agentów

## 📄 Licencja

MIT License - możesz swobodnie używać w swoich projektach.

## 👨‍💻 Autor

Stworzony jako system wsparcia dla developerów tworzących rozszerzenia Chrome i inne narzędzia.

---

**Wersja:** 1.0.0  
**Data Aktualizacji:** Listopad 2025

## 🎯 Quick Start

### Metoda 1: Interaktywna Konsola (NAJŁATWIEJSZA) 🎮
```powershell
python interactive.py
```
Rozmowa z agentem w czasie rzeczywistym - zadawaj pytania i otrzymuj odpowiedzi!

### Metoda 2: Generowanie Projektu 🚀
```powershell
python generate_project.py "Moje Super Rozszerzenie"
```
Automatycznie tworzy kompletny projekt gotowy do użycia!

### Metoda 3: Przewodnik Krok po Kroku 📚
```powershell
python how_to_use.py
```
Szczegółowy przewodnik pokazujący wszystkie możliwości agenta.

### Metoda 4: Szybka Demonstracja ⚡
```powershell
python quick_demo.py
```
Szybki przegląd możliwości w kilka sekund.

### Metoda 5: W Kodzie Python 💻
```python
from agent_manager import AgentManager
from agents import ChromeAgent

# Inicjalizacja
manager = AgentManager()
chrome = ChromeAgent()
manager.register_agent(chrome)

# Zadaj pytanie
response = chrome.process_request("How do I create a popup?")
print(response['response'])

# Wygeneruj projekt
boilerplate = chrome.generate_extension_boilerplate(
    extension_name="My Extension",
    include_content_script=True,
    include_popup=True,
    include_background=True
)
```

Gotowe! 🚀
