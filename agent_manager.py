"""
Agent Manager System
Manages different specialized agents for various development tasks.
"""

from typing import Dict, Any, Optional
from abc import ABC, abstractmethod


class BaseAgent(ABC):
    """Base class for all agents"""
    
    def __init__(self, name: str, expertise: str):
        self.name = name
        self.expertise = expertise
        self.capabilities = []
    
    @abstractmethod
    def process_request(self, request: str) -> Dict[str, Any]:
        """Process a request and return a response"""
        pass
    
    @abstractmethod
    def get_capabilities(self) -> list:
        """Return list of agent capabilities"""
        pass
    
    def introduce(self) -> str:
        """Introduce the agent"""
        return f"I am {self.name}, specialized in {self.expertise}."


class AgentManager:
    """Manages all agents in the system"""
    
    def __init__(self):
        self.agents: Dict[str, BaseAgent] = {}
    
    def register_agent(self, agent: BaseAgent) -> None:
        """Register a new agent"""
        self.agents[agent.name] = agent
        print(f"Agent '{agent.name}' registered successfully.")
    
    def get_agent(self, name: str) -> Optional[BaseAgent]:
        """Get an agent by name"""
        return self.agents.get(name)
    
    def list_agents(self) -> Dict[str, str]:
        """List all registered agents"""
        return {name: agent.expertise for name, agent in self.agents.items()}
    
    def route_request(self, agent_name: str, request: str) -> Dict[str, Any]:
        """Route a request to the appropriate agent"""
        agent = self.get_agent(agent_name)
        if agent:
            return agent.process_request(request)
        else:
            return {
                "error": f"Agent '{agent_name}' not found.",
                "available_agents": list(self.agents.keys())
            }
