import uuid
import asyncio
from typing import Awaitable

from ai_system_design.kernel.mixins import TestMixin
from ai_system_design.kernel.orchestration import SkillRegistry, Params, Result


class TestOrchestration(TestMixin):
    def test(self):
        skill_registry = SkillRegistry()

        async def clean_file_skill(tid: str, p: Params) -> Result: 
            self.logger.debug(f"Task {tid} started: Cleaning skill 'skill_router/{p['skill']}' for '{p['file_path']}' executing...")
            return {"skill": "clean_file", "file_path": "path/to/file", "content": "Cleaned content."}
        async def process_file_skill(tid: str, p: Params) -> Result: 
            self.logger.debug(f"Task {tid} started: Processing skill 'skill_router/{p['skill']}' for '{p['file_path']}' executing...")
            return {"skill": "process_file", "file_path": "path/to/file", "content": "0000 1111"}
        async def format_file_skill(tid: str, p: Params) -> Result: 
            self.logger.debug(f"Task {tid} started: Formating skill 'skill_router/{p['skill']}' for '{p['file_path']}' executing...")
            return {"skill": "format_file", "file_path": "path/to/file", "content": "Hello world!"}
        
        skill_registry.add_skill("clean_file",  clean_file_skill)
        skill_registry.add_skill("process_file", process_file_skill)
        skill_registry.add_skill("format_file", format_file_skill)

        skill_router = skill_registry.build_router()

        async def results() -> tuple[Result, ...]:
            r_t1 = await skill_router.execute(str(uuid.uuid1()), {"skill": "clean_file", "file_path": "path/to/file", "content": "ra/w content."})
            r_t2 = await skill_router.execute(str(uuid.uuid1()), {"skill": "process_file", "file_path": "path/to/file", "content": "Claned content."})
            r_t3 = await skill_router.execute(str(uuid.uuid1()), {"skill": "format_file", "file_path": "path/to/file", "content": "0000 1111"})
            return r_t1, r_t2, r_t3
        
        r_t1, r_t2, r_t3 = asyncio.run(results())

        assert r_t1 == {"skill": "clean_file", "file_path": "path/to/file", "content": "Cleaned content."}
        assert r_t2 == {"skill": "process_file", "file_path": "path/to/file", "content": "0000 1111"}
        assert r_t3 == {"skill": "format_file", "file_path": "path/to/file", "content": "Hello world!"}