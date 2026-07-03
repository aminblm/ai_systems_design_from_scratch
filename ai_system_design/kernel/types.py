from typing import Any, TypeAlias
from collections.abc import Callable, Awaitable, MutableMapping
from typing_extensions import Buffer


ReadableBuffer: TypeAlias = Buffer  
WritableBuffer: TypeAlias = Buffer  

Params: TypeAlias = MutableMapping[str, Any]
Result: TypeAlias = MutableMapping[str, Any]

Skill: TypeAlias = Callable[[str, Params], Awaitable[Result]]