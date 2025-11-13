"""
Interaktywna konsola Chrome Agent
Rozmowa z agentem w czasie rzeczywistym.
"""

from agent_manager import AgentManager
from agents import ChromeAgent
import json


def main():
    print("="*70)
    print("  🤖 CHROME AGENT - INTERAKTYWNA KONSOLA")
    print("="*70)
    print()
    
    # Inicjalizacja
    manager = AgentManager()
    chrome_agent = ChromeAgent()
    manager.register_agent(chrome_agent)
    
    print(f"✅ {chrome_agent.introduce()}")
    print()
    print("📋 Możliwości:")
    for i, cap in enumerate(chrome_agent.get_capabilities(), 1):
        print(f"   {i:2}. {cap}")
    
    print("\n" + "="*70)
    print("💬 Zadawaj pytania (wpisz 'exit' aby zakończyć)")
    print("="*70)
    print()
    print("Przykładowe pytania:")
    print("  • Jak utworzyć manifest?")
    print("  • Tell me about content scripts")
    print("  • How to create a popup?")
    print("  • What are Chrome APIs?")
    print("  • Security best practices")
    print("  • How to publish my extension?")
    print()
    
    # Główna pętla
    while True:
        try:
            # Pobierz pytanie
            question = input("❓ Twoje pytanie: ").strip()
            
            # Sprawdź czy użytkownik chce zakończyć
            if question.lower() in ['exit', 'quit', 'q', 'koniec']:
                print("\n👋 Do zobaczenia!")
                break
            
            # Puste pytanie
            if not question:
                continue
            
            # Specjalne komendy
            if question.lower() in ['help', 'pomoc']:
                print("\n📚 Dostępne komendy:")
                print("   • exit/quit - Wyjście")
                print("   • capabilities - Pokaż możliwości")
                print("   • generate - Wygeneruj rozszerzenie")
                print("   Lub zadaj dowolne pytanie!\n")
                continue
            
            if question.lower() in ['capabilities', 'możliwości']:
                print("\n📋 Możliwości agenta:")
                for i, cap in enumerate(chrome_agent.get_capabilities(), 1):
                    print(f"   {i:2}. {cap}")
                print()
                continue
            
            if question.lower().startswith('generate'):
                print("\n🔧 Generuję rozszerzenie...")
                parts = question.split(maxsplit=1)
                name = parts[1] if len(parts) > 1 else "My Extension"
                
                boilerplate = chrome_agent.generate_extension_boilerplate(
                    extension_name=name,
                    include_content_script=True,
                    include_popup=True,
                    include_background=True
                )
                
                print(f"\n✅ Wygenerowano: {boilerplate['extension_name']}")
                print(f"📄 Pliki ({len(boilerplate['files'])}):")
                for filename in boilerplate['files'].keys():
                    print(f"   • {filename}")
                print("\n📝 Kolejne kroki:")
                for step in boilerplate['instructions']:
                    print(f"   {step}")
                print()
                continue
            
            # Przetwórz pytanie
            print()
            response = chrome_agent.process_request(question)
            
            # Wyświetl odpowiedź
            print(f"📌 {response['topic']}")
            print(f"💬 {response['response']}")
            print()
            
            # Dodatkowe informacje
            if 'best_practices' in response:
                print("✅ Best Practices:")
                for i, practice in enumerate(response['best_practices'][:5], 1):
                    print(f"   {i}. {practice}")
                print()
            
            if 'common_apis' in response:
                print("🔧 Common APIs:")
                for api in response['common_apis'][:5]:
                    print(f"   • {api}")
                print()
            
            if 'tips' in response:
                print("💡 Tips:")
                for tip in response['tips']:
                    print(f"   • {tip}")
                print()
            
            if 'templates' in response:
                print(f"📄 Dostępne szablony: {list(response['templates'].keys())}")
                print()
            
            if 'example_code' in response:
                print("📝 Przykładowy kod:")
                print("   (Użyj 'show code' aby zobaczyć pełny kod)")
                print()
            
            if 'documentation' in response:
                print(f"📚 Dokumentacja: {response['documentation']}")
                print()
            
            if 'publishing_steps' in response:
                print("📦 Kroki publikacji:")
                for step in response['publishing_steps'][:3]:
                    print(f"   {step}")
                if len(response['publishing_steps']) > 3:
                    print(f"   ... i {len(response['publishing_steps']) - 3} więcej")
                print()
            
        except KeyboardInterrupt:
            print("\n\n👋 Przerwano przez użytkownika. Do zobaczenia!")
            break
        except Exception as e:
            print(f"\n❌ Błąd: {e}")
            print("Spróbuj ponownie.\n")


if __name__ == "__main__":
    main()
