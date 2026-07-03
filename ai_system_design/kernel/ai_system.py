
"""The formal AI System contract for all platform modules."""

from abc import ABC, abstractmethod
from typing import Dict, Any

from ai_system_design import LoggableMixin, AISystemStatus


class AISystem(ABC, LoggableMixin):
    """The formal contract for all platform modules."""

    @abstractmethod
    def initialize(self, config: Dict[str, Any]) -> bool:
        """Sets up internal state before execution."""
        pass

    @abstractmethod
    def execute(self, task_id: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Performs the core capability of the module."""
        pass

    @property
    @abstractmethod
    def status(self) -> int:
        """Returns the operational state of the module."""
        pass

    def run(self) -> None: ...
        # 1. self.initialize()
        # 2. self.execute()