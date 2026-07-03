
"""Debugger Class."""

from typing import Any
from pprint import pprint
import pdb 

from ai_system_design.kernel.mixins import LoggableMixin   


class Debugger(LoggableMixin):
    """Debugger Class."""
    def __init__(self) -> None:
        super().__init__()
        self.logger.info("Debugger initialized.")

    def __repr__(self) -> str:
        """Debugger method."""
        return str(self.__dict__)

    def debug(self, arg: Any) -> None:
        """Debug function used for debugging"""
        self.logger.debug(f"----------------------------DEBUGGING---------------------------")
        self.logger.debug("")
        pprint(f"{arg=}")
        self.logger.debug("")
        self.logger.debug(f"----------------------------------------------------------------")
        pdb.set_trace()