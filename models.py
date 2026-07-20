from dataclasses import dataclass, field
from typing import Dict, Any

@dataclass
class User:
    username: str
    quota: int
    executed: int = 0

    def has_quota(self) -> bool:
        return self.executed < self.quota

    def consume_quota(self) -> bool:
        if self.has_quota():
            self.executed += 1
            return True
        return False

    def reset_quota(self) -> None:
        self.executed = 0


@dataclass
class Task:
    username: str
    scheduled_time: str
    action: str
    params: Dict[str, Any] = field(default_factory=dict)

    def get_param(self, key: str, default: Any = None) -> Any:
        return self.params.get(key, default)
