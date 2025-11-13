"""
Quick interactive demo of Chrome Agent
Run this for a quick test of the chrome_agent functionality.
"""

from agent_manager import AgentManager
from agents import ChromeAgent


def main():
    print("🚀 Chrome Extension Development Agent - Quick Demo\n")
    
    # Setup
    manager = AgentManager()
    chrome_agent = ChromeAgent()
    manager.register_agent(chrome_agent)
    
    print(f"✅ {chrome_agent.introduce()}\n")
    
    # Quick demo questions
    questions = [
        "How do I create a manifest?",
        "Tell me about content scripts",
        "What are security best practices?"
    ]
    
    for i, question in enumerate(questions, 1):
        print(f"\n{'='*60}")
        print(f"Question {i}: {question}")
        print('='*60)
        
        response = chrome_agent.process_request(question)
        print(f"\n📌 {response['topic']}")
        print(f"💬 {response['response']}\n")
        
        if 'best_practices' in response:
            print("Best Practices:")
            for practice in response['best_practices'][:3]:
                print(f"  • {practice}")
    
    print("\n\n" + "="*60)
    print("✨ Demo completed! For more examples, run: python example_usage.py")
    print("="*60)


if __name__ == "__main__":
    main()
