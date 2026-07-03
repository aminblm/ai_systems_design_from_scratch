from enum import IntEnum

from ai_system_design.kernel.types import Skill, Params, Result
from ai_system_design.kernel.exceptions import SkillError


class SkillStatus(IntEnum): UNINITIALIZED = 0; INITIALIZED = 1; IDLE = 3; PROCESSING = 4; ERROR = 5


class SkillRouter:
    def __init__(self, skills: dict[str, Skill]) -> None:
        self._skills = skills

    async def execute(self, task_id: str, params: Params) -> Result:
        skill_name = params.get("skill")
        if not skill_name or skill_name not in self._skills:
            raise SkillError(f"Skill {skill_name} not found.")
        return await self._skills[skill_name](task_id, params) 
    

class SkillRegistry:
    def __init__(self) -> None:
        self._registry: dict[str, Skill] = {}

    def add_skill(self, name: str, skill: Skill):
        self._registry[name] = skill

    def build_router(self) -> SkillRouter:
        return SkillRouter(self._registry.copy())
    
