"""
Interaktywny przewodnik użycia Chrome Agent
Uruchom ten skrypt, aby zobaczyć jak używać agenta krok po kroku.
"""

from agent_manager import AgentManager
from agents import ChromeAgent
import json


def print_header(text):
    """Wyświetl nagłówek"""
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70 + "\n")


def print_info(text):
    """Wyświetl informację"""
    print(f"ℹ️  {text}")


def print_success(text):
    """Wyświetl sukces"""
    print(f"✅ {text}")


def print_code(code, language="python"):
    """Wyświetl kod"""
    print(f"\n```{language}")
    print(code)
    print("```\n")


def main():
    print_header("🚀 PRZEWODNIK UŻYCIA CHROME AGENT")
    
    # ===================================================================
    # KROK 1: Inicjalizacja
    # ===================================================================
    print_header("KROK 1: Inicjalizacja Systemu")
    
    print_info("Najpierw tworzymy manager i rejestrujemy agenta:")
    print_code("""from agent_manager import AgentManager
from agents import ChromeAgent

# Utwórz manager agentów
manager = AgentManager()

# Utwórz Chrome Agent
chrome_agent = ChromeAgent()

# Zarejestruj agenta
manager.register_agent(chrome_agent)""")
    
    # Wykonaj kod
    manager = AgentManager()
    chrome_agent = ChromeAgent()
    manager.register_agent(chrome_agent)
    
    print_success("System zainicjalizowany!")
    
    # ===================================================================
    # KROK 2: Poznaj Agenta
    # ===================================================================
    print_header("KROK 2: Poznaj Możliwości Agenta")
    
    print_info("Sprawdźmy co potrafi nasz agent:")
    print_code("""# Przedstawienie agenta
print(chrome_agent.introduce())

# Lista możliwości
capabilities = chrome_agent.get_capabilities()
for i, cap in enumerate(capabilities, 1):
    print(f"{i}. {cap}")""")
    
    print(f"🤖 {chrome_agent.introduce()}\n")
    print("📋 Możliwości:")
    for i, cap in enumerate(chrome_agent.get_capabilities(), 1):
        print(f"   {i}. {cap}")
    
    # ===================================================================
    # KROK 3: Zadawanie Pytań
    # ===================================================================
    print_header("KROK 3: Zadawanie Pytań Agentowi")
    
    print_info("Możesz zadawać pytania na różne tematy:")
    print_code("""# Metoda 1: Bezpośrednio przez agenta
response = chrome_agent.process_request("Jak utworzyć manifest?")

# Metoda 2: Przez manager
response = manager.route_request("chrome_agent", "Jak utworzyć manifest?")

print(response)""")
    
    # Przykład 1
    print("\n📌 Przykład 1: Pytanie o manifest")
    response = chrome_agent.process_request("Jak utworzyć manifest?")
    print(f"   Temat: {response['topic']}")
    print(f"   Odpowiedź: {response['response']}")
    print(f"   Dostępne szablony: {list(response['templates'].keys())}")
    
    # Przykład 2
    print("\n📌 Przykład 2: Pytanie o content scripts")
    response = chrome_agent.process_request("Tell me about content scripts")
    print(f"   Temat: {response['topic']}")
    print(f"   Odpowiedź: {response['response']}")
    print(f"   Best practices (pierwsze 3):")
    for practice in response['best_practices'][:3]:
        print(f"      • {practice}")
    
    # ===================================================================
    # KROK 4: Różne Typy Zapytań
    # ===================================================================
    print_header("KROK 4: Różne Typy Zapytań")
    
    print_info("Agent rozpoznaje różne typy zapytań:")
    
    queries = {
        "Manifest": "How do I create a manifest?",
        "Content Scripts": "Tell me about content scripts",
        "Popup": "How to create a popup?",
        "Background": "Explain service workers",
        "Architecture": "What's the best structure?",
        "APIs": "What Chrome APIs are available?",
        "Security": "Security best practices",
        "Publishing": "How to publish my extension?"
    }
    
    print_code(f"""# Przykłady różnych pytań:
queries = {json.dumps(queries, indent=4, ensure_ascii=False)}

for topic, question in queries.items():
    response = chrome_agent.process_request(question)
    print(f"{{topic}}: {{response['topic']}}")""")
    
    print("🔍 Obsługiwane tematy:")
    for topic, question in queries.items():
        response = chrome_agent.process_request(question)
        print(f"   ✓ {topic:15} → {response['topic']}")
    
    # ===================================================================
    # KROK 5: Generowanie Boilerplate
    # ===================================================================
    print_header("KROK 5: Generowanie Gotowego Rozszerzenia")
    
    print_info("Agent może wygenerować kompletny boilerplate:")
    print_code("""# Wygeneruj kompletne rozszerzenie
boilerplate = chrome_agent.generate_extension_boilerplate(
    extension_name="Moje Super Rozszerzenie",
    include_content_script=True,
    include_popup=True,
    include_background=True
)

# Wyświetl wygenerowane pliki
print(f"Nazwa: {boilerplate['extension_name']}")
print(f"Pliki: {len(boilerplate['files'])}")

for filename in boilerplate['files'].keys():
    print(f"  • {filename}")

# Zapisz pliki
for filename, content in boilerplate['files'].items():
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"✅ Zapisano: {filename}")""")
    
    # Przykład generowania
    boilerplate = chrome_agent.generate_extension_boilerplate(
        extension_name="Demo Extension",
        include_content_script=True,
        include_popup=True,
        include_background=True
    )
    
    print(f"📦 Wygenerowano: {boilerplate['extension_name']}")
    print(f"📄 Liczba plików: {len(boilerplate['files'])}")
    print("\n   Wygenerowane pliki:")
    for filename in boilerplate['files'].keys():
        print(f"      • {filename}")
    
    # ===================================================================
    # KROK 6: Praktyczne Przykłady
    # ===================================================================
    print_header("KROK 6: Praktyczne Przykłady Użycia")
    
    print_info("Przykład 1: Prosty skrypt")
    print_code("""# simple_query.py
from agent_manager import AgentManager
from agents import ChromeAgent

manager = AgentManager()
chrome_agent = ChromeAgent()
manager.register_agent(chrome_agent)

# Zadaj pytanie
response = chrome_agent.process_request("How to create a popup?")

# Wyświetl odpowiedź
print(f"Temat: {response['topic']}")
print(f"Odpowiedź: {response['response']}")

# Wyświetl przykładowy kod
if 'example_structure' in response:
    print("\\nHTML:")
    print(response['example_structure']['html'])""")
    
    print_info("Przykład 2: Interaktywna konsola")
    print_code("""# interactive.py
from agent_manager import AgentManager
from agents import ChromeAgent

manager = AgentManager()
chrome_agent = ChromeAgent()
manager.register_agent(chrome_agent)

print("Chrome Agent - Interaktywna Konsola")
print("Wpisz 'quit' aby zakończyć\\n")

while True:
    question = input("Twoje pytanie: ")
    
    if question.lower() in ['quit', 'exit', 'q']:
        break
    
    response = chrome_agent.process_request(question)
    print(f"\\n{response['topic']}")
    print(f"{response['response']}\\n")
    
    if 'best_practices' in response:
        print("Best Practices:")
        for practice in response['best_practices'][:3]:
            print(f"  • {practice}")
    print()""")
    
    print_info("Przykład 3: Automatyczne generowanie projektu")
    print_code("""# generate_project.py
from agent_manager import AgentManager
from agents import ChromeAgent
import os

manager = AgentManager()
chrome_agent = ChromeAgent()
manager.register_agent(chrome_agent)

# Wygeneruj rozszerzenie
boilerplate = chrome_agent.generate_extension_boilerplate(
    extension_name="My Extension",
    include_content_script=True,
    include_popup=True,
    include_background=True
)

# Utwórz katalog projektu
project_dir = "my-extension"
os.makedirs(project_dir, exist_ok=True)
os.makedirs(f"{project_dir}/icons", exist_ok=True)

# Zapisz wszystkie pliki
for filename, content in boilerplate['files'].items():
    filepath = os.path.join(project_dir, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"✅ Utworzono: {filepath}")

print(f"\\n✅ Projekt utworzony w katalogu: {project_dir}")
print("\\nKolejne kroki:")
for step in boilerplate['instructions']:
    print(f"  {step}")""")
    
    # ===================================================================
    # PODSUMOWANIE
    # ===================================================================
    print_header("📚 PODSUMOWANIE")
    
    print("""
🎯 PODSTAWOWE UŻYCIE:

1️⃣  Inicjalizacja:
    manager = AgentManager()
    chrome_agent = ChromeAgent()
    manager.register_agent(chrome_agent)

2️⃣  Zadawanie pytań:
    response = chrome_agent.process_request("pytanie")

3️⃣  Generowanie projektu:
    boilerplate = chrome_agent.generate_extension_boilerplate(...)

4️⃣  Sprawdzanie możliwości:
    chrome_agent.get_capabilities()


📝 DOSTĘPNE SKRYPTY:

• python quick_demo.py      - Szybka demonstracja
• python example_usage.py   - Pełne przykłady
• python how_to_use.py       - Ten przewodnik


🔗 PRZYDATNE ZASOBY:

• README.md                  - Pełna dokumentacja
• agents/chrome_agent.py     - Kod źródłowy agenta
• agent_manager.py           - System zarządzania


💡 WSKAZÓWKI:

✓ Agent rozpoznaje pytania po słowach kluczowych
✓ Możesz pytać po polsku lub angielsku
✓ Każda odpowiedź zawiera best practices
✓ Generator tworzy gotowy do użycia kod
✓ Wszystkie przykłady są zgodne z Manifest V3


🚀 GOTOWY DO DZIAŁANIA!

Wypróbuj teraz:
    response = chrome_agent.process_request("How do I start?")
    print(response)
""")
    
    print_header("✨ DZIĘKUJEMY ZA UŻYCIE CHROME AGENT!")


if __name__ == "__main__":
    main()
