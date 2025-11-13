"""
Example usage of the Chrome Agent
Demonstrates how to interact with the chrome_agent for Chrome extension development.
"""

from agent_manager import AgentManager
from agents import ChromeAgent
import json


def print_section(title: str):
    """Print a formatted section header"""
    print("\n" + "=" * 80)
    print(f" {title}")
    print("=" * 80 + "\n")


def print_response(response: dict):
    """Pretty print agent response"""
    print(json.dumps(response, indent=2, ensure_ascii=False))


def main():
    # Initialize the agent manager
    manager = AgentManager()
    
    # Create and register the Chrome Agent
    chrome_agent = ChromeAgent()
    manager.register_agent(chrome_agent)
    
    print_section("Welcome to Chrome Extension Development Agent")
    print(chrome_agent.introduce())
    print(f"\nCapabilities: {len(chrome_agent.get_capabilities())} specialized areas")
    for i, capability in enumerate(chrome_agent.get_capabilities(), 1):
        print(f"  {i}. {capability}")
    
    # Example 1: Get manifest information
    print_section("Example 1: Manifest Configuration")
    response = chrome_agent.process_request("How do I create a manifest.json file?")
    print_response(response)
    
    # Example 2: Content script development
    print_section("Example 2: Content Scripts")
    response = chrome_agent.process_request("Tell me about content scripts")
    print(f"Topic: {response['topic']}")
    print(f"Response: {response['response']}")
    print(f"\nBest Practices:")
    for practice in response['best_practices']:
        print(f"  • {practice}")
    
    # Example 3: Popup interface
    print_section("Example 3: Popup Interface")
    response = chrome_agent.process_request("How do I create a popup for my extension?")
    print(f"Topic: {response['topic']}")
    print(f"Response: {response['response']}")
    print(f"\nExample Structure:")
    print(f"HTML preview:\n{response['example_structure']['html'][:200]}...")
    
    # Example 4: Background service worker
    print_section("Example 4: Background Service Worker")
    response = chrome_agent.process_request("Explain background service workers")
    print(f"Topic: {response['topic']}")
    print(f"Response: {response['response']}")
    print(f"\nCommon APIs:")
    for api in response['common_apis']:
        print(f"  • {api}")
    
    # Example 5: Architecture guidance
    print_section("Example 5: Extension Architecture")
    response = chrome_agent.process_request("What's the best architecture for my extension?")
    print(f"Response: {response['response']}")
    print(f"\nProject Structure:\n{response['project_structure']['structure']}")
    
    # Example 6: Chrome API information
    print_section("Example 6: Chrome APIs")
    response = chrome_agent.process_request("What Chrome APIs are available?")
    print(f"Topic: {response['topic']}")
    print(f"\nCommonly Used APIs:")
    for api, description in list(response['commonly_used_apis'].items())[:5]:
        print(f"  • {api}: {description}")
    
    # Example 7: Security best practices
    print_section("Example 7: Security Best Practices")
    response = chrome_agent.process_request("What are security best practices?")
    print(f"Topic: {response['topic']}")
    print(f"\nBest Practices:")
    for practice in response['best_practices'][:5]:
        print(f"  • {practice}")
    
    # Example 8: Publishing guidance
    print_section("Example 8: Publishing to Chrome Web Store")
    response = chrome_agent.process_request("How do I publish my extension?")
    print(f"Topic: {response['topic']}")
    print(f"\nPublishing Steps:")
    for step in response['publishing_steps']:
        print(f"  {step}")
    
    # Example 9: Generate complete boilerplate
    print_section("Example 9: Generate Extension Boilerplate")
    boilerplate = chrome_agent.generate_extension_boilerplate(
        extension_name="My Awesome Extension",
        include_content_script=True,
        include_popup=True,
        include_background=True
    )
    print(f"Generated boilerplate for: {boilerplate['extension_name']}")
    print(f"\nFiles created: {len(boilerplate['files'])}")
    for filename in boilerplate['files'].keys():
        print(f"  • {filename}")
    print(f"\nInstructions:")
    for instruction in boilerplate['instructions']:
        print(f"  {instruction}")
    
    # Example 10: List all agents
    print_section("Example 10: Agent System")
    print("All registered agents:")
    agents = manager.list_agents()
    for name, expertise in agents.items():
        print(f"  • {name}: {expertise}")
    
    # Interactive example
    print_section("Interactive Example")
    print("You can now ask questions to the Chrome Agent:")
    print("Example questions:")
    print("  • 'How do I create a manifest?'")
    print("  • 'Tell me about content scripts'")
    print("  • 'What are Chrome APIs?'")
    print("  • 'How to publish to Chrome Web Store?'")
    print("\nTry routing requests through the agent manager:")
    print("  result = manager.route_request('chrome_agent', 'your question here')")


if __name__ == "__main__":
    main()
