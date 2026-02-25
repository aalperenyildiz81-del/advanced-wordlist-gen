"""Plugin manager for extensibility."""

from typing import Dict, List, Any, Type
from .base import PluginBase
import logging


logger = logging.getLogger(__name__)


class PluginManager:
    """Manages plugin system."""
    
    def __init__(self):
        """Initialize plugin manager."""
        self.plugins: Dict[str, PluginBase] = {}
    
    def register_plugin(self, plugin_class: Type[PluginBase], config: Dict[str, Any]) -> None:
        """Register a plugin.
        
        Args:
            plugin_class: Plugin class
            config: Plugin configuration
        """
        try:
            plugin = plugin_class()
            plugin.initialize(config)
            self.plugins[plugin.name] = plugin
            logger.info(f"Registered plugin: {plugin.name}")
        except Exception as e:
            logger.error(f"Failed to register plugin: {e}")
    
    def unregister_plugin(self, plugin_name: str) -> None:
        """Unregister a plugin.
        
        Args:
            plugin_name: Name of plugin to unregister
        """
        if plugin_name in self.plugins:
            del self.plugins[plugin_name]
            logger.info(f"Unregistered plugin: {plugin_name}")
    
    def enable_plugin(self, plugin_name: str) -> None:
        """Enable a plugin."""
        if plugin_name in self.plugins:
            self.plugins[plugin_name].on_enable()
            logger.info(f"Enabled plugin: {plugin_name}")
    
    def disable_plugin(self, plugin_name: str) -> None:
        """Disable a plugin."""
        if plugin_name in self.plugins:
            self.plugins[plugin_name].on_disable()
            logger.info(f"Disabled plugin: {plugin_name}")
    
    def execute_plugin(self, plugin_name: str, data: Any) -> Any:
        """Execute plugin logic.
        
        Args:
            plugin_name: Name of plugin
            data: Input data
            
        Returns:
            Plugin execution result
        """
        if plugin_name not in self.plugins:
            logger.error(f"Plugin not found: {plugin_name}")
            return None
        
        plugin = self.plugins[plugin_name]
        if not plugin.enabled:
            logger.warning(f"Plugin is disabled: {plugin_name}")
            return None
        
        return plugin.execute(data)
    
    def get_plugin_info(self, plugin_name: str) -> Dict[str, Any]:
        """Get plugin information."""
        if plugin_name not in self.plugins:
            return None
        return self.plugins[plugin_name].get_info()
    
    def list_plugins(self) -> List[Dict[str, Any]]:
        """List all plugins."""
        return [plugin.get_info() for plugin in self.plugins.values()]
