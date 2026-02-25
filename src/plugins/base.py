"""Plugin system base classes."""

from abc import ABC, abstractmethod
from typing import Dict, Any


class PluginBase(ABC):
    """Base class for plugins."""
    
    def __init__(self, name: str, version: str = "1.0.0"):
        """Initialize plugin.
        
        Args:
            name: Plugin name
            version: Plugin version
        """
        self.name = name
        self.version = version
        self.enabled = True
    
    @abstractmethod
    def initialize(self, config: Dict[str, Any]) -> None:
        """Initialize plugin with config."""
        pass
    
    @abstractmethod
    def execute(self, data: Any) -> Any:
        """Execute plugin logic."""
        pass
    
    def on_enable(self) -> None:
        """Called when plugin is enabled."""
        self.enabled = True
    
    def on_disable(self) -> None:
        """Called when plugin is disabled."""
        self.enabled = False
    
    def get_info(self) -> Dict[str, Any]:
        """Get plugin information."""
        return {
            "name": self.name,
            "version": self.version,
            "enabled": self.enabled,
        }
